# Artifact Verification

Use this for existing APK, AAB, IPA, HAP, or App Pack files.

## Evidence to Capture

- Absolute artifact path, size, hash, and build timestamp when available.
- Identifier: Android package, iOS Bundle ID, or HarmonyOS bundle name.
- Version: version name and monotonically increasing code/build number.
- Signing state: certificate fingerprint, profile identity, entitlements, or tool verification output.
- Release mode and store format. Debug, simulator, unsigned, or ad-hoc artifacts are not store-ready unless the store explicitly accepts that format.

## Tooling

- Android: prefer `apksigner verify --print-certs`, `bundletool dump manifest`, `aapt dump badging`, or Android Studio tooling.
- iOS: prefer `codesign -dv`, `security cms -D`, `plutil`, and `xcrun altool` or Transporter logs on macOS.
- HarmonyOS: prefer DevEco/AppGallery tooling and package inspection commands from current official docs.

If a tool is unavailable, mark the field as `manual-review` and state the exact command or environment needed. Never declare an artifact ready from filename alone.
