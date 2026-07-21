---
name: uniapp-build-sign-zh-cn
description: 用于构建、打包、签名或验证 uni-app/uni-app x 的 Android APK/AAB、iOS IPA/Archive 或 HarmonyOS HAP/App Pack，包括发布预检、签名就绪、主机/工具链限制、标识符、版本、证书、Profile 和商店包体检查。
---

# Uni-app 三端构建与签名

用证据指导 Android、iOS 和 HarmonyOS 构建/签名工作。不得臆造凭据或平台限制。

## 开始

1. 确定项目根目录、uni-app/uni-app x 类型、目标平台、构建模式、目标商店、包标识符、版本名称/代码和包体路径。
2. 除非用户只问概念问题，否则运行只读预检：

```powershell
python C:\Users\Administrator\.codex\skills\uniapp-build-sign-zh-cn\scripts\preflight.py <project-root> --format markdown
```

3. 只加载目标平台需要的参考资料：

| 目标 | 参考文件 |
| --- | --- |
| Android APK/AAB | `references/android.md` |
| iOS Archive/IPA | `references/ios.md` |
| HarmonyOS HAP/App Pack | `references/harmonyos.md` |
| 现有包体验证 | `references/artifact-verification.md` |
| HBuilderX JSONC 清单、生成图标和跨平台项目模式 | `references/hbuilderx-project-patterns.md` |

4. 实际提交或不可逆签名变更前核验最新官方文档。平台要求、控制台界面、证书规则和商店格式都具有时效性。

## 约束

- 不得打印、存储或推测 Keystore 密码、私钥、Provisioning 秘密、API 令牌、Apple 凭据、AppGallery Connect 密钥或环境变量值。
- Windows 上本地 iOS Archive/签名应标记为不可用，除非流程使用 HBuilderX 云打包、macOS 构建主机或带 Xcode 的 CI。
- 区分调试安装包和发布/商店包。不得把调试 APK、Ad Hoc IPA、模拟器构建或未签名 HAP 称为商店就绪。
- 声明打包成功前必须有包体证据：文件路径、大小、可获取的构建时间、标识符、版本、签名状态和目标商店格式。
- 缺少必需工具、证书、Profile 或官方来源核验时，报告 `blocked` 或 `unknown`，不得用通用建议填补空白。
- HBuilderX `manifest.json` 按 JSONC 而非严格 JSON 处理。注释和尾随逗号是正常格式，不得误报无效清单阻塞。

## 输出

按顺序使用以下标题：

1. `结论`：按目标平台和包体说明就绪状态。
2. `证据`：清单字段、工具检测、包体检查、命令输出、官方来源和新鲜度时间。
3. `影响`：受影响的平台、商店、版本和发布门禁。
4. `整改`：按依赖顺序列出最小改动。
5. `验证`：证明每项修复的精确命令或控制台证据。
6. `未知项`：缺失事实及其重要性。

## 预检结果语义

- `ready`：请求的本地操作所需项目事实和本地工具均已具备。
- `blocked`：缺少必需事实、主机或工具。
- `manual-review`：静态检查无法证明状态，或签名材料必须在不暴露秘密的前提下人工检查。
- `not-applicable`：此主机无法在本地构建目标平台，或用户未请求该目标。
