# 平台包体证据

验证最终 APK/AAB、IPA、HAP 或 App Pack 时使用。

## Android

优先使用当前官方工具：`aapt`、`apkanalyzer`、`apksigner`、`bundletool`、Android Studio 或 Gradle 输出。提取 Manifest 权限、包名、版本、签名、SDK 版本、导出组件和嵌入式 SDK 线索。工具不可用时将 APK/AAB 标记为 `manual-review`。

## iOS

检查 IPA ZIP 内容：`Payload/*.app/Info.plist`、`NS...UsageDescription` 键、`PrivacyInfo.xcprivacy`、Entitlements、嵌入框架和 Provisioning。签名证据使用 macOS 工具。

## HarmonyOS

检查 HAP/App Pack JSON 清单中的 Bundle 名、权限、模块/设备类型和签名元数据。最终包校验优先使用 DevEco/AppGallery 官方工具。

最终包体可能与源码不同，因为原生插件、云打包、构建变体和商店工具可能注入权限或隐私清单。
