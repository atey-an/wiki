---
name: uniapp-build-sign
description: Use when building, packaging, signing, or verifying uni-app or uni-app x Android APK/AAB, iOS IPA/Archive, or HarmonyOS HAP/App Pack artifacts, including release preflight, signing readiness, host/toolchain limits, identifiers, versions, certificates, profiles, and store-ready artifact checks.
---

# Uni-app Build Sign

Guide Android, iOS, and HarmonyOS build/sign work with evidence. Do not improvise credentials or platform limits.

## Start

1. Identify project root, uni-app versus uni-app x, requested targets, build mode, expected stores, package identifiers, version names/codes, and artifact paths.
2. Run the read-only preflight unless the user only asks a conceptual question:

```powershell
python C:\Users\Administrator\.codex\skills\uniapp-build-sign\scripts\preflight.py <project-root> --format markdown
```

3. Load only the reference needed for the target:

| Target | Reference |
| --- | --- |
| Android APK/AAB | `references/android.md` |
| iOS Archive/IPA | `references/ios.md` |
| HarmonyOS HAP/App Pack | `references/harmonyos.md` |
| Existing artifact verification | `references/artifact-verification.md` |
| HBuilderX JSONC manifest, generated icons, and cross-platform project patterns | `references/hbuilderx-project-patterns.md` |

4. Verify current official documentation before real submission or irreversible signing changes. Treat platform requirements, console UI, certificate rules, and store formats as time-sensitive.

## Guardrails

- Never print, store, or infer keystore passwords, private keys, provisioning secrets, API tokens, Apple credentials, AppGallery Connect keys, or environment variable values.
- On Windows, mark local iOS archive/signing unavailable unless the workflow uses HBuilderX cloud packaging, a macOS build host, or CI with Xcode.
- Separate debug install artifacts from release/store artifacts. Do not call a debug APK, ad-hoc IPA, simulator build, or unsigned HAP store-ready.
- Require artifact evidence before saying packaging succeeded: file path, size, build timestamp if available, identifier, version, signing state, and target store format.
- If a required tool, certificate, profile, or official-source check is missing, report `blocked` or `unknown`; do not fill gaps with generic advice.
- Treat HBuilderX `manifest.json` as JSONC, not strict JSON. Comments and trailing commas are normal and must not cause a false invalid-manifest blocker.

## Output

Use these headings in order:

1. `结论`: readiness by target and artifact.
2. `证据`: manifest fields, tool detection, artifact checks, command output, official source and freshness time.
3. `影响`: affected platforms, stores, versions, and release gates.
4. `整改`: minimum changes in dependency order.
5. `验证`: exact command or console evidence proving each fix.
6. `未知项`: missing facts and why they matter.

## Preflight Result Semantics

- `ready`: required project facts and local tooling are present for the requested local action.
- `blocked`: a required fact or host/tool is absent.
- `manual-review`: static inspection cannot prove the state, or signing material must be checked without exposing secrets.
- `not-applicable`: target cannot be built locally on this host, or the user did not request it.
