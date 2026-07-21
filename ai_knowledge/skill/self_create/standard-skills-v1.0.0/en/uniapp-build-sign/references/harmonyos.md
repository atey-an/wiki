# HarmonyOS HAP and App Pack

Use this when the target is HarmonyOS HAP/App Pack packaging, signing, bundle name, versioning, or AppGallery release readiness.

## Required Facts

- HarmonyOS project type, bundle name, version code/name, module list, and target device types.
- Signing certificate/profile route and AppGallery Connect app identity.
- Permissions and privacy declarations present in HarmonyOS config files and final package.
- `app-harmony.distribute`, `harmony-configs/build-profile.json5`, and `harmony-configs/entry/src/main/module.json5` if the project carries a custom HarmonyOS native config directory.

## Workflow

1. Run preflight and identify HarmonyOS bundle name/version fields.
2. Confirm DevEco Studio or CI tooling is available for the requested build path.
3. Verify signing material by safe metadata only: certificate/profile names, fingerprints, expiration, and app binding.
4. Build release HAP/App Pack for the intended device type and distribution channel.
5. Verify artifact identity, signature, module list, permissions, and privacy declarations.

## Common Blockers

- Bundle name mismatches AppGallery Connect.
- Debug signing or missing release profile.
- Signing passwords embedded in `manifest.json` or committed config. Move them to protected local/CI secrets and rotate exposed credentials.
- Absolute certificate/profile paths that only work on one developer machine.
- Device type or module packaging differs from the store listing.
- Permissions added by native modules are not disclosed in privacy material.

## Mature Project Checks

- Parse JSON5-style HarmonyOS config files, including trailing commas.
- Compare `app-harmony.distribute.bundleName` with AppGallery Connect and final HAP/App Pack identity.
- Compare `queryScheme`, `actions`, and `module.json5` ability skills so WeChat/payment/deep-link callbacks work after packaging.
- Confirm `requestPermissions` in `module.json5`, not only permissions implied by uni-app modules.
- Confirm release build profile enables the intended obfuscation and product/signing profile mapping.

Before submission, re-check current HarmonyOS and AppGallery Connect official requirements.
