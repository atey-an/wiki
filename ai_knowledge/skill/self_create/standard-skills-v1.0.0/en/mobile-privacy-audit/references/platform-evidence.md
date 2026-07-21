# Platform Evidence

Use this when verifying final APK/AAB, IPA, HAP, or App Pack artifacts.

## Android

Use official/current tooling when available: `aapt`, `apkanalyzer`, `apksigner`, `bundletool`, Android Studio, or Gradle outputs. Extract manifest permissions, package name, version, signature, SDK versions, exported components, and embedded SDK clues. If tooling is unavailable, mark APK/AAB as `manual-review`.

## iOS

Inspect IPA ZIP contents. Check `Payload/*.app/Info.plist`, `NS...UsageDescription` keys, `PrivacyInfo.xcprivacy`, entitlements, embedded frameworks, and provisioning. Use macOS tools for signing evidence.

## HarmonyOS

Inspect HAP/App Pack JSON manifests for bundle name, permissions, module/device type, and signing metadata. Prefer DevEco/AppGallery official tooling for final package validation.

Final artifacts can differ from source because native plugins, cloud packaging, build flavors, and store tooling may inject permissions or privacy manifests.
