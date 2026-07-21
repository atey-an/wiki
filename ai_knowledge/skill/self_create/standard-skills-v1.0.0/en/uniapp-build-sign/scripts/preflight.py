#!/usr/bin/env python3
import argparse
import json
import platform
import re
import shutil
from pathlib import Path

SECRET_SUBSTRINGS = ("password", "passwd", "secret", "token", "private", "apikey", "api_key", "keypassword", "storepassword")
SECRET_EXACT_KEYS = {"key", "clientsecret", "appsecret"}


def redact(value):
    if isinstance(value, dict):
        redacted = {}
        for key, item in value.items():
            if is_sensitive_key(key):
                redacted[key] = "[REDACTED]"
            else:
                redacted[key] = redact(item)
        return redacted
    if isinstance(value, list):
        return [redact(item) for item in value]
    return value


def is_sensitive_key(key):
    lower = str(key).lower()
    return lower in SECRET_EXACT_KEYS or any(marker in lower for marker in SECRET_SUBSTRINGS)


def strip_json_comments(text):
    result = []
    i = 0
    in_string = False
    quote = ""
    escape = False
    while i < len(text):
        ch = text[i]
        nxt = text[i + 1] if i + 1 < len(text) else ""
        if in_string:
            result.append(ch)
            if escape:
                escape = False
            elif ch == "\\":
                escape = True
            elif ch == quote:
                in_string = False
            i += 1
            continue
        if ch in ("'", '"'):
            in_string = True
            quote = ch
            result.append('"' if ch == "'" else ch)
            i += 1
            continue
        if ch == "/" and nxt == "/":
            i += 2
            while i < len(text) and text[i] not in "\r\n":
                i += 1
            continue
        if ch == "/" and nxt == "*":
            i += 2
            while i + 1 < len(text) and not (text[i] == "*" and text[i + 1] == "/"):
                i += 1
            i += 2
            continue
        result.append(ch)
        i += 1
    return "".join(result)


def strip_trailing_commas(text):
    return re.sub(r",\s*([}\]])", r"\1", text)


def load_relaxed_json(path):
    raw = Path(path).read_text(encoding="utf-8-sig")
    try:
        return json.loads(raw), "found"
    except json.JSONDecodeError as original_error:
        cleaned = strip_trailing_commas(strip_json_comments(raw))
        try:
            return json.loads(cleaned), "found-jsonc"
        except json.JSONDecodeError:
            raise original_error


def nested(data, *keys):
    current = data
    for key in keys:
        if not isinstance(current, dict) or key not in current:
            return None
        current = current[key]
    return current


def first_value(*values):
    for value in values:
        if value not in (None, ""):
            return value
    return None


def normalize_android_permission(value):
    text = str(value)
    match = re.search(r'android:name=["\']([^"\']+)["\']', text)
    if match:
        return match.group(1)
    return text


def find_nested_keys(data, predicate, path=()):
    found = []
    if isinstance(data, dict):
        for key, value in data.items():
            current = path + (str(key),)
            if predicate(str(key), value, current):
                found.append((current, value))
            found.extend(find_nested_keys(value, predicate, current))
    elif isinstance(data, list):
        for index, value in enumerate(data):
            found.extend(find_nested_keys(value, predicate, path + (str(index),)))
    return found


def safe_list(value):
    if isinstance(value, list):
        return value
    if value in (None, ""):
        return []
    return [value]


def icon_reference_paths(manifest):
    refs = []
    app_plus = manifest.get("app-plus", {}) if isinstance(manifest, dict) else {}
    distribute = app_plus.get("distribute", {}) if isinstance(app_plus, dict) else {}
    icons = distribute.get("icons", {}) if isinstance(distribute, dict) else {}
    refs.extend(find_nested_keys(icons, lambda key, value, _path: isinstance(value, str) and value.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))))
    harmony = first_value(manifest.get("harmony"), manifest.get("harmonyos"), manifest.get("app-harmony")) or {}
    harmony_distribute = harmony.get("distribute", harmony) if isinstance(harmony, dict) else {}
    harmony_icons = harmony_distribute.get("icons", {}) if isinstance(harmony_distribute, dict) else {}
    harmony_splash = harmony_distribute.get("splashScreens", {}) if isinstance(harmony_distribute, dict) else {}
    refs.extend(find_nested_keys(harmony_icons, lambda key, value, _path: isinstance(value, str) and value.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))))
    refs.extend(find_nested_keys(harmony_splash, lambda key, value, _path: isinstance(value, str) and value.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))))
    return [{"config_path": ".".join(path), "path": value} for path, value in refs]


def inspect_asset_references(root, manifest):
    refs = []
    seen = set()
    for item in icon_reference_paths(manifest):
        value = item["path"]
        if value in seen:
            continue
        seen.add(value)
        path = Path(value)
        resolved = path if path.is_absolute() else root / value
        refs.append(
            {
                "config_path": item["config_path"],
                "path": value,
                "status": "found" if resolved.exists() else "missing",
            }
        )
    return refs


def inspect_external_harmony(root):
    module_path = root / "harmony-configs" / "entry" / "src" / "main" / "module.json5"
    build_profile_path = root / "harmony-configs" / "build-profile.json5"
    result = {
        "status": "missing",
        "module_path": str(module_path),
        "device_types": [],
        "request_permissions": [],
        "query_schemes": [],
        "product_names": [],
        "signing_config_refs": [],
    }
    if module_path.exists():
        try:
            module_data, _ = load_relaxed_json(module_path)
            module = module_data.get("module", {}) if isinstance(module_data, dict) else {}
            result["status"] = "found"
            result["device_types"] = safe_list(module.get("deviceTypes"))
            result["request_permissions"] = [
                item.get("name")
                for item in safe_list(module.get("requestPermissions"))
                if isinstance(item, dict) and item.get("name")
            ]
            result["query_schemes"] = safe_list(module.get("querySchemes"))
        except Exception as exc:
            result["status"] = "invalid"
            result["error"] = str(exc)
    if build_profile_path.exists():
        try:
            profile_data, _ = load_relaxed_json(build_profile_path)
            app = profile_data.get("app", {}) if isinstance(profile_data, dict) else {}
            products = safe_list(app.get("products"))
            result["product_names"] = [item.get("name") for item in products if isinstance(item, dict) and item.get("name")]
            result["signing_config_refs"] = [item.get("signingConfig") for item in products if isinstance(item, dict) and item.get("signingConfig")]
        except Exception as exc:
            result["build_profile_error"] = str(exc)
    return result


def inspect_project(project_root):
    root = Path(project_root).resolve()
    manifest_path = root / "manifest.json"
    result = {
        "project_root": str(root),
        "manifest": {"path": str(manifest_path), "status": "unknown"},
        "identity": {},
        "versions": {},
        "android": {"status": "manual-review"},
        "ios": {"status": "manual-review"},
        "harmonyos": {"status": "manual-review"},
        "blockers": [],
        "warnings": [],
    }

    if not manifest_path.exists():
        result["manifest"]["status"] = "missing"
        result["blockers"].append({"code": "manifest-missing", "message": "manifest.json was not found."})
        return result

    try:
        manifest, manifest_status = load_relaxed_json(manifest_path)
    except json.JSONDecodeError as exc:
        result["manifest"]["status"] = "invalid-json"
        result["blockers"].append({"code": "manifest-invalid-json", "message": f"manifest.json is invalid JSON: {exc}"})
        return result

    safe_manifest = redact(manifest)
    app_plus = manifest.get("app-plus", {}) if isinstance(manifest, dict) else {}
    distribute = app_plus.get("distribute", {}) if isinstance(app_plus, dict) else {}
    android = distribute.get("android", {}) if isinstance(distribute, dict) else {}
    ios = distribute.get("ios", {}) if isinstance(distribute, dict) else {}
    harmony = first_value(manifest.get("harmony"), manifest.get("harmonyos"), manifest.get("app-harmony")) or {}
    harmony_distribute = harmony.get("distribute", harmony) if isinstance(harmony, dict) else {}
    ios_privacy = ios.get("privacyDescription", {}) if isinstance(ios, dict) else {}
    android_permissions = first_value(android.get("permissions"), nested(app_plus, "permissions")) or []
    signing_configs = harmony_distribute.get("signingConfigs", {}) if isinstance(harmony_distribute, dict) else {}

    result["manifest"] = {
        "path": str(manifest_path),
        "status": manifest_status,
        "redacted_config": safe_manifest,
    }
    result["app_plus_modules"] = sorted((app_plus.get("modules") or {}).keys()) if isinstance(app_plus.get("modules"), dict) else []
    result["identity"] = {
        "uni_app_id": first_value(manifest.get("id"), manifest.get("appid"), manifest.get("appId")),
        "name": first_value(manifest.get("name"), manifest.get("title")),
        "description": manifest.get("description"),
    }
    result["versions"] = {
        "versionName": first_value(manifest.get("versionName"), nested(app_plus, "versionName")),
        "versionCode": first_value(manifest.get("versionCode"), nested(app_plus, "versionCode")),
    }
    result["android"] = {
        "status": "manual-review",
        "package": first_value(android.get("packagename"), android.get("packageName"), manifest.get("package")),
        "permissions": android_permissions,
        "permission_names": [normalize_android_permission(item) for item in safe_list(android_permissions)],
        "target_sdk_version": android.get("targetSdkVersion"),
        "abi_filters": safe_list(android.get("abiFilters")),
        "schemes": safe_list(android.get("schemes")),
        "signing_config_present": any(k in android for k in ("keystore", "storePassword", "keyPassword", "alias")),
    }
    result["ios"] = {
        "status": "manual-review",
        "bundle_id": first_value(ios.get("appid"), ios.get("bundleIdentifier"), manifest.get("bundleIdentifier")),
        "url_types": safe_list(ios.get("urltypes")),
        "url_scheme_whitelist": safe_list(ios.get("urlschemewhitelist")),
        "privacy_usage_descriptions_present": sorted(
            set(
                [k for k in ios.keys() if str(k).startswith("NS") and str(k).endswith("UsageDescription")]
                + [k for k in ios_privacy.keys() if str(k).startswith("NS") and str(k).endswith("UsageDescription")]
            )
        ),
    }
    result["harmonyos"] = {
        "status": "manual-review",
        "bundle_name": first_value(
            harmony_distribute.get("bundleName") if isinstance(harmony_distribute, dict) else None,
            harmony.get("bundleName") if isinstance(harmony, dict) else None,
            harmony_distribute.get("bundle_name") if isinstance(harmony_distribute, dict) else None,
            manifest.get("bundleName"),
        ),
        "query_schemes": safe_list(harmony_distribute.get("queryScheme") if isinstance(harmony_distribute, dict) else None),
        "actions": safe_list(harmony_distribute.get("actions") if isinstance(harmony_distribute, dict) else None),
        "module_names": sorted((harmony_distribute.get("modules") or {}).keys()) if isinstance(harmony_distribute.get("modules"), dict) else [],
        "signing_config_names": sorted(signing_configs.keys()) if isinstance(signing_configs, dict) else [],
        "signing_secrets_embedded": bool(find_nested_keys(signing_configs, lambda key, value, _path: is_sensitive_key(key) and value not in (None, ""))),
        "absolute_signing_paths": [
            str(value)
            for _path, value in find_nested_keys(signing_configs, lambda key, value, _path: key in {"certpath", "profile", "storeFile"} and isinstance(value, str) and Path(value).is_absolute())
        ],
        "external_config": inspect_external_harmony(root),
    }
    result["asset_references"] = inspect_asset_references(root, manifest)

    if not result["identity"]["uni_app_id"]:
        result["warnings"].append({"code": "uni-app-id-missing", "message": "No uni-app id was found in manifest.json."})
    if not result["android"]["package"]:
        result["warnings"].append({"code": "android-package-missing", "message": "No explicit Android package name was found in manifest.json; confirm the package from HBuilderX cloud packaging records or the final APK/AAB."})
    if not result["ios"]["bundle_id"]:
        result["warnings"].append({"code": "ios-bundle-id-missing", "message": "No explicit iOS Bundle ID was found in manifest.json; confirm the Bundle ID from Apple Developer/App Store Connect or the final IPA."})
    if result["manifest"]["status"] == "found-jsonc":
        result["warnings"].append({"code": "manifest-jsonc", "message": "manifest.json uses HBuilderX JSONC syntax; scanners must parse comments and trailing commas."})
    if result["harmonyos"]["signing_secrets_embedded"]:
        result["warnings"].append({"code": "signing-secrets-in-manifest", "message": "HarmonyOS signing password fields are embedded in manifest.json; move secrets to a protected local/CI secret store before sharing or committing."})
    if result["harmonyos"]["absolute_signing_paths"]:
        result["warnings"].append({"code": "absolute-signing-paths", "message": "HarmonyOS signing config uses absolute local certificate/profile paths; document per-developer path mapping or use CI secrets."})
    for asset in result["asset_references"]:
        if asset["status"] == "missing":
            result["warnings"].append({"code": "asset-reference-not-in-worktree", "message": f"Referenced asset is not present in the current worktree and may be generated during packaging: {asset['path']}"})
    return result


def detect_tools():
    os_name = platform.system()
    tools = {
        "host": {"os": os_name, "machine": platform.machine()},
        "node": {"path": shutil.which("node")},
        "npm": {"path": shutil.which("npm")},
        "java": {"path": shutil.which("java")},
        "gradle": {"path": shutil.which("gradle")},
        "adb": {"path": shutil.which("adb")},
        "xcodebuild": {"path": shutil.which("xcodebuild")},
        "hdc": {"path": shutil.which("hdc")},
    }
    if os_name == "Darwin" and tools["xcodebuild"]["path"]:
        tools["ios_local_archive"] = {"status": "available", "reason": "macOS host with xcodebuild detected."}
    else:
        tools["ios_local_archive"] = {"status": "unavailable", "reason": "Local iOS archive/signing requires macOS with Xcode, or a separate cloud/CI build flow."}
    return tools


def build_report(project_root):
    return {"project": inspect_project(project_root), "tools": detect_tools()}


def render_markdown(report):
    project = report["project"]
    tools = report["tools"]
    lines = [
        "# Uni-app Build Preflight",
        "",
        f"- Project: `{project['project_root']}`",
        f"- Manifest: {project['manifest']['status']}",
        f"- App: {project['identity'].get('name') or 'unknown'}",
        f"- Uni-app ID: {project['identity'].get('uni_app_id') or 'unknown'}",
        f"- Version: {project['versions'].get('versionName') or 'unknown'} ({project['versions'].get('versionCode') or 'unknown'})",
        f"- Android package: {project['android'].get('package') or 'unknown'}",
        f"- Android target SDK: {project['android'].get('target_sdk_version') or 'unknown'}",
        f"- Android ABIs: {', '.join(project['android'].get('abi_filters') or []) or 'unknown'}",
        f"- iOS bundle ID: {project['ios'].get('bundle_id') or 'unknown'}",
        f"- iOS usage descriptions: {', '.join(project['ios'].get('privacy_usage_descriptions_present') or []) or 'none'}",
        f"- HarmonyOS bundle: {project['harmonyos'].get('bundle_name') or 'unknown'}",
        f"- HarmonyOS external config: {project['harmonyos'].get('external_config', {}).get('status', 'unknown')}",
        f"- Host OS: {tools['host']['os']}",
        f"- iOS local archive: {tools['ios_local_archive']['status']} - {tools['ios_local_archive']['reason']}",
        "",
        "## Blockers",
    ]
    if project["blockers"]:
        lines.extend(f"- {item['code']}: {item['message']}" for item in project["blockers"])
    else:
        lines.append("- None detected by static preflight.")
    if project["warnings"]:
        lines.append("")
        lines.append("## Warnings")
        lines.extend(f"- {item['code']}: {item['message']}" for item in project["warnings"])
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Read-only uni-app build/sign preflight.")
    parser.add_argument("project_root")
    parser.add_argument("--format", choices=("json", "markdown"), default="json")
    parser.add_argument("--output")
    args = parser.parse_args(argv)

    report = build_report(args.project_root)
    output = json.dumps(report, ensure_ascii=False, indent=2) if args.format == "json" else render_markdown(report)
    if args.output:
        Path(args.output).write_text(output, encoding="utf-8")
    else:
        print(output)
    return 1 if report["project"]["blockers"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
