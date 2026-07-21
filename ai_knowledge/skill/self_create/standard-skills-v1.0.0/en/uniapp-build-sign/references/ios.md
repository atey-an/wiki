# iOS Archive and IPA

Use this when the target is iOS Archive, IPA export, signing identity, provisioning profile, Bundle ID, capabilities, or App Store/TestFlight upload.

## Host Rule

Local archive/signing requires macOS with Xcode. On Windows, report local iOS archive/signing as unavailable unless the user provides a cloud packaging, macOS CI, or remote Mac flow.

## Required Facts

- Apple Developer Team ID, Bundle ID, version, build number, capabilities, entitlements, and export method.
- Signing route: automatic Xcode signing, manual provisioning profile, HBuilderX cloud packaging, or CI.
- App Store Connect app record and SKU when store submission is in scope.
- Privacy usage descriptions and any Apple privacy manifest files packaged in the final IPA.
- URL schemes, `LSApplicationQueriesSchemes`, Associated Domains, and Universal Links for WeChat, payment, map, and deep-link flows.

## Workflow

1. Run preflight for project metadata.
2. Verify Bundle ID and capabilities match the Apple Developer portal and provisioning profile.
3. Build Archive on a macOS/Xcode path or verified cloud/CI path.
4. Export IPA for the correct distribution method.
5. Verify IPA contents, entitlements, embedded provisioning, version/build, and privacy strings.

## Common Blockers

- Bundle ID mismatch between manifest, profile, and App Store Connect.
- Missing `NS...UsageDescription` for APIs or SDKs that access protected resources.
- `manifest.json` has `privacyDescription` but a custom `Info.plist` diverges from it. Compare both and verify the final IPA.
- Debug/development profile used for App Store distribution.
- Windows host without a remote/cloud iOS build path.
- `dSYMs` disabled for release, reducing crash-symbolication quality. This may be acceptable only if another crash-symbolication path exists.

Before upload, verify current Apple documentation and App Store Connect UI requirements from official sources.
