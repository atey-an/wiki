---
name: payment-apple-pay-zh-cn
description: 用于在 iOS、Web 或商户后端流程中集成、设计、审查、调试或加固 Apple Pay，包括商户验证、支付令牌、支持的卡组织、域名验证、证书、PSP/收单处理、退款和交易验证。
---

# Apple Pay 支付

Apple Pay 是钱包和令牌化方式，通常不是独立的商户结算系统。必须确认由哪个处理商或收单机构解密或处理 Apple Pay 令牌。

## 开始

1. 确定平台：iOS App、Web 或应用内浏览器。
2. 确定处理商/收单机构：Stripe、Adyen、Braintree、PayPal、银行收单机构或直连 Apple Pay。
3. 收集事实：商户标识、域名验证、商户验证地址、支持的卡组织、国家/币种、PSP 令牌流程、退款流程和订单模型。
4. 阅读 `references/apple-pay.md`。

## 约束

- 不得将 Apple Pay 授权界面视为最终结算结果。
- 后端必须创建并验证订单金额。
- 标记已支付前验证 PSP/收单结果和 Webhook。
- 商户身份证书和私钥不得进入源码管理。
- Web 版 Apple Pay 必须验证域名和商户会话。

## 输出

使用以下标题：`结论`、`证据`、`影响`、`整改`、`验证`、`未知项`。
