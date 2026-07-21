# 标准 Skill 双语包

- 版本：`1.0.0`
- 生成日期：`2026-07-21`
- 英文标准版：`en/`
- 简体中文标准版：`zh-CN/`
- Skill 数量：每种语言 16 个，共 32 个

## 版本关系

中英文目录采用相同的文件结构和能力范围。中文版目录名增加 `-zh-cn`，可以与英文版同时安装；中文版的 frontmatter、界面提示和跨 Skill 路由也全部使用该后缀。Python 脚本和测试逻辑保持一致，只翻译面向 AI 和开发者的说明文字。

版本号放在本索引中，不写入 `SKILL.md` frontmatter，因为标准 Codex Skill frontmatter 只保留 `name` 和 `description`。

## Skill 映射

| 英文版 | 简体中文版 | 用途 |
| --- | --- | --- |
| `md-skill-converter` | `md-skill-converter-zh-cn` | 将知识库纯 Markdown Skill 还原为标准 Skill |
| `uniapp-release` | `uniapp-release-zh-cn` | 统筹三端构建、隐私、上架和驳回整改 |
| `uniapp-build-sign` | `uniapp-build-sign-zh-cn` | Android、iOS、HarmonyOS 构建、签名与包体验证 |
| `mobile-privacy-audit` | `mobile-privacy-audit-zh-cn` | 权限、SDK、包体和隐私披露一致性审计 |
| `mobile-store-submit` | `mobile-store-submit-zh-cn` | Apple、Google 和国内应用商店上架准备 |
| `mobile-review-fix` | `mobile-review-fix-zh-cn` | 审核驳回分类、整改、回归和回复 |
| `payment-wechat-pay` | `payment-wechat-pay-zh-cn` | 微信支付 |
| `payment-alipay` | `payment-alipay-zh-cn` | 支付宝支付 |
| `payment-unionpay` | `payment-unionpay-zh-cn` | 银联与云闪付 |
| `payment-card-acquiring` | `payment-card-acquiring-zh-cn` | 银行卡收单、3-D Secure 与 PCI |
| `payment-apple-pay` | `payment-apple-pay-zh-cn` | Apple Pay |
| `payment-google-pay` | `payment-google-pay-zh-cn` | Google Pay |
| `payment-paypal` | `payment-paypal-zh-cn` | PayPal |
| `payment-stripe` | `payment-stripe-zh-cn` | Stripe |
| `payment-aggregator` | `payment-aggregator-zh-cn` | 聚合支付与分账 |
| `payment-bank-transfer` | `payment-bank-transfer-zh-cn` | 银行转账、应收匹配与人工确认 |

## 安装

安装某种语言时，将该语言目录下的 Skill 子目录复制到 Codex Skill 目录：

```text
C:\Users\Administrator\.codex\skills\
```

可以只安装需要的 Skill，也可以同时安装中英文版。若同时安装，中文请求优先显式指定带 `-zh-cn` 的名称，例如：

```text
使用 $mobile-privacy-audit-zh-cn 审计这个 uni-app 项目的隐私一致性。
```

## 校验结果

- 32 个 `SKILL.md` 均通过 `quick_validate.py`。
- 中英文目录的相对文件结构一一对应。
- 所有文件均为有效 UTF-8。
- `uniapp-build-sign` 自带测试：7 项通过。
- `mobile-privacy-audit` 自带测试：6 项通过。
- 英文源 Skill 中原有的 3 个乱码 `agents/openai.yaml` 已在本交付包中重建为有效 UTF-8；未改动已安装的源目录。
