# HBuilderX 项目模式

使用 HBuilderX、云打包或混合生成/原生配置的真实 uni-app 项目使用本参考。

## 按 HBuilderX 方式解析配置

- 将 `manifest.json` 视为 JSONC：块注释、行注释和尾随逗号都很常见。
- 提取构建事实时，将 HarmonyOS `*.json5` 文件作为宽松 JSON 处理。
- 不得仅因严格 JSON 解析器无法读取其他方面有效的 HBuilderX 配置，就判定预检失败。

## 跨平台身份

分别验证以下身份：

- uni-app app id：DCloud/HBuilderX 项目身份。
- Android 包名：来自显式 Manifest 配置、HBuilderX 云打包回执或最终 APK/AAB。
- iOS Bundle ID：来自 Apple Developer/App Store Connect、HBuilderX 打包记录或最终 IPA。
- HarmonyOS Bundle 名：来自 `app-harmony.distribute.bundleName`、AppGallery Connect 和最终 HAP/App Pack。

Android 或 iOS 标识未在源码配置中明确时，报告 `unknown` 并要求最终包体或控制台证据。

## 原生隐私门禁

Android 发布存在 `androidPrivacy.json` 时检查：

- `prompt: template` 或等效原生提示。
- 政策和用户协议链接可访问。
- SDK 不得在同意前初始化时，`disagreeMode.loadNativePlugins` 为 false。
- 文案提及应用实际使用的敏感数据和 SDK 类别。

该检查属于构建就绪，因为 SDK 加载顺序可能在 JavaScript 隐私弹窗运行前就已决定。

## 生成资源

`unpackage/res/icons/...` 路径可能由 HBuilderX 生成，在干净工作树中不存在。将其报告为源码树警告，并在发布前验证生成包体。

## 秘密处理

签名密码、私钥、P12 密码、API 令牌和地图 SDK Key 不得出现在日志或报告中。如果它们存在于已提交配置：

- 报告风险但不得打印具体值。
- 建议将值迁移到受保护的本地文件或 CI 密钥变量。
- 仓库已共享给签名负责人以外人员时，建议轮换凭据。
