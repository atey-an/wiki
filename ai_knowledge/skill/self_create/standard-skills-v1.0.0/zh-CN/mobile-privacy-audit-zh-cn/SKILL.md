---
name: mobile-privacy-audit-zh-cn
description: 用于审计 uni-app、Android、iOS 或 HarmonyOS 项目的移动应用隐私一致性，尤其适用于权限声明、敏感 API、第三方 SDK、隐私政策文案、商店隐私表单、SDK 同意时机、APK/AAB/IPA/HAP 包体证据，以及隐私或权限类审核驳回。
---

# 移动应用隐私审计

审计实际行为、声明权限、最终包体、第三方 SDK 和隐私披露之间的一致性。静态分析用于收集证据，不代表法务批准。

## 开始

1. 确定项目根目录、目标平台、目标商店、包体路径、政策 URL/文件、SDK 清单和同意流程。
2. 文件可用时运行只读审计器：

```powershell
python C:\Users\Administrator\.codex\skills\mobile-privacy-audit-zh-cn\scripts\audit_privacy.py <project-root> --format markdown
```

检查 APK、AAB、IPA、HAP 或 App Pack 时增加 `--artifact <path>`。

3. 只按需加载参考资料：

| 需要 | 参考文件 |
| --- | --- |
| 问题状态和证据层 | `references/evidence-model.md` |
| APK/AAB/IPA/HAP 证据提取 | `references/platform-evidence.md` |
| 第三方 SDK 同意时机 | `references/sdk-consent.md` |
| 报告格式和严重级别 | `references/report-schema.md` |

## 证据层

得出结论前检查四层证据：

- 源码行为：敏感 API、原生桥接调用、SDK 初始化、启动代码。
- 声明配置：`manifest.json`、Android Manifest 权限、iOS 用途说明、HarmonyOS 权限 JSON，以及已提供的商店隐私表单。
- 最终包体：APK/AAB/IPA/HAP 内容，因为插件和原生构建可能在源码审查后注入权限。
- 隐私披露：隐私政策文案、应用内权限用途说明、商店隐私问卷答案。

## 问题状态

- `aligned`：针对具体数据类型，行为、声明、包体和披露一致。
- `used-undisclosed`：代码或 SDK 证据表明存在收集/使用，但政策或商店披露缺失或过于笼统。
- `used-undeclared`：代码或包体证据表明存在使用，但缺少平台必需权限或用途说明。
- `declared-unused`：存在权限、用途说明或披露，但当前静态证据未发现匹配行为。
- `manual-review`：静态证据不能确定、工具不可用、SDK 混淆/动态加载，或需要验证运行时/服务端行为。

## 约束

- 不得根据静态分析宣称法律合规、监管批准或保证商店审核通过。
- 除非提供运行时证据，否则混淆 SDK、远程配置、热更新、服务端处理、WebView 和动态加载代码都标为 `manual-review`。
- 对密钥、令牌、审核凭据和未公开政策草稿进行脱敏。
- 每个不一致项都引用文件路径、行号或包体成员、数据类型、预期披露/声明和精确验证步骤。
- 实际行为或权限应删除、延迟到同意后或变更时，不得只修改文案。

## 输出

按顺序使用以下标题：

1. `结论`：各平台隐私就绪状态和最高风险问题。
2. `证据`：带时间戳或路径的源码、配置、包体、政策证据。
3. `影响`：受影响的商店检查、权限、SDK、数据主体和发布门禁。
4. `整改`：按依赖顺序列出代码、配置、政策和商店表单改动。
5. `验证`：可重复的静态、包体和动态检查。
6. `未知项`：尚未确认的运行时、法务、SDK 或控制台事实。
