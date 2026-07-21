# 包体验证

检查现有 APK、AAB、IPA、HAP 或 App Pack 文件时使用。

## 需要采集的证据

- 包体绝对路径、大小、哈希和可获取的构建时间戳。
- 标识符：Android 包名、iOS Bundle ID 或 HarmonyOS Bundle 名。
- 版本：版本名称和单调递增的版本代码/构建号。
- 签名状态：证书指纹、Profile 身份、Entitlements 或工具验证输出。
- 发布模式和商店格式。除非商店明确接受，否则调试、模拟器、未签名或 Ad Hoc 包体不属于商店就绪。

## 工具

- Android：优先使用 `apksigner verify --print-certs`、`bundletool dump manifest`、`aapt dump badging` 或 Android Studio 工具。
- iOS：在 macOS 上优先使用 `codesign -dv`、`security cms -D`、`plutil`、`xcrun altool` 或 Transporter 日志。
- HarmonyOS：优先使用 DevEco/AppGallery 工具和最新官方文档中的包体检查命令。

工具不可用时，将字段标为 `manual-review`，并说明所需的精确命令或环境。不得仅凭文件名声明包体就绪。
