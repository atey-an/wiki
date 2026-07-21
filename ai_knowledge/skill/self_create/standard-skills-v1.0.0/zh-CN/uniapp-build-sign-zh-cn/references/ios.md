# iOS Archive 与 IPA

目标为 iOS Archive、IPA 导出、签名身份、Provisioning Profile、Bundle ID、Capabilities 或 App Store/TestFlight 上传时使用。

## 主机规则

本地 Archive/签名需要安装 Xcode 的 macOS。Windows 上应报告本地 iOS Archive/签名不可用，除非用户提供云打包、macOS CI 或远程 Mac 流程。

## 必需事实

- Apple Developer Team ID、Bundle ID、版本、构建号、Capabilities、Entitlements 和导出方式。
- 签名路径：Xcode 自动签名、手动 Provisioning Profile、HBuilderX 云打包或 CI。
- 涉及商店提交时的 App Store Connect 应用记录和 SKU。
- 最终 IPA 中的隐私用途说明和所有 Apple 隐私清单文件。
- 微信、支付、地图和深链流程使用的 URL Schemes、`LSApplicationQueriesSchemes`、Associated Domains 和 Universal Links。

## 工作流

1. 对项目元数据运行预检。
2. 验证 Bundle ID 和 Capabilities 与 Apple Developer 门户及 Provisioning Profile 一致。
3. 在 macOS/Xcode 路径或已验证的云/CI 路径构建 Archive。
4. 为正确分发方式导出 IPA。
5. 验证 IPA 内容、Entitlements、嵌入式 Provisioning、版本/构建号和隐私文案。

## 常见阻塞

- Manifest、Profile 和 App Store Connect 之间 Bundle ID 不一致。
- 访问受保护资源的 API 或 SDK 缺少 `NS...UsageDescription`。
- `manifest.json` 有 `privacyDescription`，但自定义 `Info.plist` 与其不同。比较两者并验证最终 IPA。
- App Store 分发使用调试/开发 Profile。
- Windows 主机没有远程/云 iOS 构建路径。
- 发布版禁用 `dSYMs`，降低崩溃符号化质量。只有存在其他崩溃符号化路径时才可能接受。

上传前从官方来源核验最新 Apple 文档和 App Store Connect 界面要求。
