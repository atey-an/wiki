#!/usr/bin/env python3
import argparse
import json
import plistlib
import re
import zipfile
from pathlib import Path

SKIP_DIRS = {".git", "node_modules", "dist", "unpackage", "build", ".hbuilderx", ".idea"}
MAX_FILE_BYTES = 512 * 1024

DATA_TYPES = {
    "location": {
        "apis": [r"\buni\.getLocation\b", r"\bnavigator\.geolocation\b", r"\bplus\.geolocation\b"],
        "permissions": ["ACCESS_FINE_LOCATION", "ACCESS_COARSE_LOCATION", "ohos.permission.LOCATION"],
        "policy": ["位置", "定位", "location", "地理"],
    },
    "camera": {
        "apis": [r"\buni\.chooseImage\b", r"\bcamera\b", r"\bplus\.camera\b"],
        "permissions": ["CAMERA", "ohos.permission.CAMERA"],
        "policy": ["相机", "拍照", "camera", "摄像头"],
    },
    "microphone": {
        "apis": [r"\buni\.startRecord\b", r"\bRecorderManager\b", r"\bmicrophone\b"],
        "permissions": ["RECORD_AUDIO", "MICROPHONE", "ohos.permission.MICROPHONE"],
        "policy": ["麦克风", "录音", "microphone", "audio"],
    },
    "contacts": {
        "apis": [r"\bplus\.contacts\b", r"\bchooseContact\b"],
        "permissions": ["READ_CONTACTS", "WRITE_CONTACTS", "ohos.permission.READ_CONTACTS"],
        "policy": ["通讯录", "联系人", "contacts"],
    },
    "device": {
        "apis": [r"\bgetSystemInfo\b", r"\bgetDeviceInfo\b", r"\bIMEI\b", r"\bOAID\b"],
        "permissions": ["READ_PHONE_STATE", "ohos.permission.APPROXIMATELY_LOCATION"],
        "policy": ["设备", "device", "imei", "oaid", "android id"],
    },
}

SDK_PATTERNS = {
    "umeng": ["umeng", "友盟"],
    "bugly": ["bugly", "腾讯 Bugly", "腾讯bugly"],
    "jpush": ["jpush", "极光"],
    "amap": ["amap", "高德"],
    "firebase": ["firebase"],
}


def safe_read(path):
    try:
        if path.stat().st_size > MAX_FILE_BYTES:
            return None
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return None


def iter_files(root):
    root = Path(root)
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        yield path


def evidence(path, line_no, kind, value, data_type=None):
    return {"path": str(path), "line": line_no, "kind": kind, "value": value, "data_type": data_type}


def scan_source(root):
    items = []
    sdk_items = []
    for path in iter_files(root):
        if path.suffix.lower() not in {".js", ".ts", ".vue", ".uts", ".json", ".html"}:
            continue
        text = safe_read(path)
        if text is None:
            continue
        for index, line in enumerate(text.splitlines(), start=1):
            for data_type, rule in DATA_TYPES.items():
                for pattern in rule["apis"]:
                    if re.search(pattern, line, re.IGNORECASE):
                        items.append(evidence(path, index, "sensitive-api", pattern, data_type))
            lowered = line.lower()
            for sdk, markers in SDK_PATTERNS.items():
                if any(marker.lower() in lowered for marker in markers):
                    sdk_items.append(evidence(path, index, "sdk-reference", sdk))
                if re.search(r"\b(init|start|register)\s*\(", lowered) and any(marker.lower() in lowered for marker in markers):
                    sdk_items.append(evidence(path, index, "sdk-init-candidate", sdk))
    return items, sdk_items


def load_json(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8-sig"))
    except Exception:
        return None


def flatten_strings(value):
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        out = []
        for item in value:
            out.extend(flatten_strings(item))
        return out
    if isinstance(value, dict):
        out = []
        for item in value.values():
            out.extend(flatten_strings(item))
        return out
    return []


def scan_manifest(root):
    path = Path(root) / "manifest.json"
    data = load_json(path)
    permissions = []
    usage = []
    if not isinstance(data, dict):
        return {"permissions": permissions, "usage_descriptions": usage, "raw_present": False}

    for text in flatten_strings(data):
        if "permission" in text.lower() or text.startswith("android.permission.") or text.startswith("ohos.permission."):
            permissions.append(evidence(path, None, "permission", text))
        if text.startswith("NS") or "UsageDescription" in text:
            usage.append(evidence(path, None, "ios-usage-description", text))
    return {"permissions": permissions, "usage_descriptions": usage, "raw_present": True}


def scan_dependencies(root):
    path = Path(root) / "package.json"
    data = load_json(path)
    items = []
    if not isinstance(data, dict):
        return items
    deps = {}
    for key in ("dependencies", "devDependencies", "uni_modules"):
        if isinstance(data.get(key), dict):
            deps.update(data[key])
    for name, version in deps.items():
        lowered = name.lower()
        for sdk, markers in SDK_PATTERNS.items():
            if any(marker.lower() in lowered for marker in markers):
                items.append(evidence(path, None, "dependency-sdk", f"{name}@{version}", sdk))
    return items


def scan_policy(root):
    policy_files = []
    for path in iter_files(root):
        name = path.name.lower()
        if "privacy" in name or "隐私" in name:
            if path.suffix.lower() in {".md", ".txt", ".html", ".htm"}:
                text = safe_read(path)
                if text:
                    policy_files.append((path, text))
    disclosures = {}
    for data_type, rule in DATA_TYPES.items():
        disclosures[data_type] = []
        for path, text in policy_files:
            lower = text.lower()
            for marker in rule["policy"]:
                if marker.lower() in lower and not is_negative_policy_statement(lower, marker.lower()):
                    disclosures[data_type].append(evidence(path, None, "policy-disclosure", marker, data_type))
                    break
    sdk_disclosures = []
    for path, text in policy_files:
        lower = text.lower()
        for sdk, markers in SDK_PATTERNS.items():
            if any(marker.lower() in lower for marker in markers):
                sdk_disclosures.append(evidence(path, None, "policy-sdk-disclosure", sdk))
    return {"files": [str(path) for path, _ in policy_files], "data_disclosures": disclosures, "sdk_disclosures": sdk_disclosures}


def is_negative_policy_statement(text, marker):
    for negative in ("不会", "不收集", "不会收集", "不使用", "不会使用", "不获取", "not collect", "do not collect", "does not collect"):
        index = text.find(marker)
        while index != -1:
            window = text[max(0, index - 12) : index + len(marker) + 12]
            if negative in window:
                return True
            index = text.find(marker, index + len(marker))
    return False


def permission_matches(data_type, permission_items):
    markers = DATA_TYPES[data_type]["permissions"]
    return [item for item in permission_items if any(marker.lower() in str(item["value"]).lower() for marker in markers)]


def data_type_for_permission(permission):
    for data_type, rule in DATA_TYPES.items():
        if any(marker.lower() in str(permission).lower() for marker in rule["permissions"]):
            return data_type
    return None


def extract_ipa(path):
    evidence_items = []
    with zipfile.ZipFile(path) as zf:
        for member in zf.namelist():
            if member.endswith("Info.plist"):
                try:
                    data = plistlib.loads(zf.read(member))
                    for key, value in data.items():
                        if str(key).startswith("NS") and str(key).endswith("UsageDescription"):
                            evidence_items.append({"artifact": str(path), "member": member, "kind": "ios-usage-description", "value": {key: value}})
                except Exception as exc:
                    evidence_items.append({"artifact": str(path), "member": member, "kind": "manual-review", "value": f"Info.plist parse failed: {exc}"})
            if member.endswith("PrivacyInfo.xcprivacy"):
                evidence_items.append({"artifact": str(path), "member": member, "kind": "ios-privacy-manifest", "value": "present"})
    return evidence_items


def extract_hap(path):
    evidence_items = []
    with zipfile.ZipFile(path) as zf:
        for member in zf.namelist():
            if member.endswith((".json", "module.json", "config.json")):
                try:
                    data = json.loads(zf.read(member).decode("utf-8"))
                except Exception:
                    continue
                for text in flatten_strings(data):
                    if "permission" in text.lower() or text.startswith("ohos.permission."):
                        evidence_items.append({"artifact": str(path), "member": member, "kind": "permission", "value": text})
    return evidence_items


def scan_artifacts(artifacts):
    items = []
    manual = []
    for artifact in artifacts or []:
        path = Path(artifact)
        suffix = path.suffix.lower()
        try:
            if suffix == ".ipa":
                items.extend(extract_ipa(path))
            elif suffix in {".hap", ".app"}:
                items.extend(extract_hap(path))
            elif suffix in {".apk", ".aab"}:
                manual.append({"artifact": str(path), "kind": "manual-review", "value": "APK/AAB manifest extraction requires apksigner/aapt/bundletool in this environment."})
            else:
                manual.append({"artifact": str(path), "kind": "manual-review", "value": "Unsupported artifact type."})
        except Exception as exc:
            manual.append({"artifact": str(path), "kind": "manual-review", "value": f"Artifact inspection failed: {exc}"})
    return items + manual


def build_findings(source, manifest, policy, dependencies, sdk_source, artifacts):
    findings = []
    source_by_type = {data_type: [item for item in source if item["data_type"] == data_type] for data_type in DATA_TYPES}
    permission_items = manifest["permissions"] + [
        {"value": item["value"], "path": item.get("artifact"), "kind": "artifact-permission"}
        for item in artifacts
        if item.get("kind") == "permission"
    ]
    disclosed = policy["data_disclosures"]

    for data_type in DATA_TYPES:
        used = bool(source_by_type[data_type])
        declared = bool(permission_matches(data_type, permission_items))
        policy_ok = bool(disclosed.get(data_type))
        if used and declared and policy_ok:
            findings.append({"data_type": data_type, "state": "aligned", "summary": f"{data_type} use has source, declaration, and policy evidence."})
        else:
            if used and not policy_ok:
                findings.append({"data_type": data_type, "state": "used-undisclosed", "summary": f"{data_type} source evidence exists but no matching policy disclosure was found."})
            if used and not declared:
                findings.append({"data_type": data_type, "state": "used-undeclared", "summary": f"{data_type} source evidence exists but no matching permission declaration was found."})
            if (declared or policy_ok) and not used:
                findings.append({"data_type": data_type, "state": "declared-unused", "summary": f"{data_type} is declared or disclosed, but no matching static source behavior was found."})

    sdk_names = {item["data_type"] or item["value"].split("@")[0].lower() for item in dependencies + sdk_source}
    for sdk in sorted(sdk_names):
        if sdk:
            findings.append({"data_type": "sdk", "state": "manual-review", "summary": f"SDK evidence for {sdk} requires consent-timing and vendor-behavior review."})
    for item in artifacts:
        if item.get("kind") == "manual-review":
            findings.append({"data_type": "artifact", "state": "manual-review", "summary": f"{Path(item.get('artifact', '')).suffix.upper().lstrip('.')} artifact requires manual review: {item['value']}"})
    return findings


def audit_project(project_root, artifacts=None):
    root = Path(project_root).resolve()
    source, sdk_source = scan_source(root)
    manifest = scan_manifest(root)
    dependencies = scan_dependencies(root)
    policy = scan_policy(root)
    artifact_items = scan_artifacts(artifacts or [])
    findings = build_findings(source, manifest, policy, dependencies, sdk_source, artifact_items)
    severity_order = {"used-undisclosed": 4, "used-undeclared": 4, "manual-review": 3, "declared-unused": 2, "aligned": 1}
    highest = max([severity_order.get(item["state"], 0) for item in findings], default=0)
    return {
        "project_root": str(root),
        "summary": {
            "status": "review-needed" if highest >= 3 else "ready-with-static-evidence" if findings else "manual-review",
            "legal_limit": "Static analysis does not prove legal compliance or store approval.",
        },
        "findings": findings,
        "evidence": {
            "source": source,
            "manifest": manifest,
            "dependencies": dependencies,
            "sdk_source": sdk_source,
            "policy": policy,
            "artifacts": artifact_items,
        },
    }


def render_markdown(result):
    lines = [
        "# Mobile Privacy Audit",
        "",
        f"- Project: `{result['project_root']}`",
        f"- Status: {result['summary']['status']}",
        f"- Limit: {result['summary']['legal_limit']}",
        "",
        "## Findings",
    ]
    if result["findings"]:
        for finding in result["findings"]:
            lines.append(f"- `{finding['state']}` `{finding['data_type']}`: {finding['summary']}")
    else:
        lines.append("- No findings from static evidence; manual review is still required for runtime/server-side behavior.")
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Read-only mobile privacy consistency auditor.")
    parser.add_argument("project_root")
    parser.add_argument("--artifact", action="append", default=[])
    parser.add_argument("--format", choices=("json", "markdown"), default="json")
    parser.add_argument("--output")
    args = parser.parse_args(argv)

    result = audit_project(args.project_root, artifacts=args.artifact)
    output = json.dumps(result, ensure_ascii=False, indent=2) if args.format == "json" else render_markdown(result)
    if args.output:
        Path(args.output).write_text(output, encoding="utf-8")
    else:
        print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
