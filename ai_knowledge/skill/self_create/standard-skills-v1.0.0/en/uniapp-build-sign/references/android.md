# Android APK/AAB

Use this when the target is Android release packaging, signing, APK/AAB selection, or store artifact checks.

## Required Facts

- `manifest.json` app name, uni-app id, Android package name, `versionName`, and `versionCode`.
- Target stores. Google Play normally requires AAB; many domestic stores accept APK and may have their own reinforcement/signature checks.
- Signing mode: local, HBuilderX cloud packaging, CI, or store-provided re-signing workflow.
- Keystore path, alias, certificate fingerprint, and validity period. Never request or print passwords.

## Workflow

1. Run the preflight script and inspect Android package/version fields.
2. Decide artifact type per target store. Record the evidence and source date for any store-specific requirement.
3. Verify release signing. Use certificate fingerprints or tool output, not password values.
4. Confirm release mode, min/target SDK, ABI choices, app icon/name, native privacy prompt, privacy policy URL, and permission list.
5. Verify the produced APK/AAB with `references/artifact-verification.md`.

## Common Blockers

- Package name differs from store console registration.
- `manifest.json` lacks an explicit package name and the package is only known from HBuilderX cloud packaging records or the final APK/AAB.
- Version code not incremented over the latest submitted version.
- Debug certificate, unsigned artifact, or missing v2/v3/v4 signature evidence.
- Privacy-sensitive permissions appear after plugin/native build injection.
- `targetSdkVersion` lags store requirements; verify current target API requirements before a new release.

## Mature Project Checks

- Normalize Android permission XML strings to permission names before comparing privacy disclosures.
- Keep `abiFilters` explicit for release packages, commonly `armeabi-v7a` and `arm64-v8a` when both 32-bit and 64-bit support are required.
- If `androidPrivacy.json` exists, inspect `prompt`, policy links, `disagreeMode.loadNativePlugins`, and whether native plugins load before consent.
- Treat `unpackage/res/icons/...` references as generated-path candidates. Verify generated assets before packaging, but do not fail source preflight solely because `unpackage` is absent from a clean checkout.

Before submission, re-check current Android, Google Play, and each domestic store's official release requirements.
