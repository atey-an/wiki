---
name: payment-stripe-zh-cn
description: 用于集成、设计、审查、调试或加固 Stripe Checkout、PaymentIntents、SetupIntents、订阅、发票、退款、争议、Webhook、幂等键、Connect、保存支付方式，以及通过 Stripe 处理的银行卡和钱包支付。
---

# Stripe 支付

实施前查阅 Stripe 最新文档和对应 API 版本行为。Stripe 包含多种产品，应选择满足业务模型的最简单方案。

## 开始

1. 确定产品：Checkout、PaymentIntents、SetupIntents、Billing/订阅、发票、Connect、退款或争议。
2. 收集事实：账户模式、API 版本、币种、请款方式、客户模型、支付方式、Webhook 端点密钥、幂等策略和税务/发票需求。
3. 阅读 `references/stripe.md`。
4. 除非业务需要自定义支付界面，否则优先选择 Stripe Checkout。

## 约束

- 状态变更前使用端点密钥验证 Webhook 签名。
- 创建、请款和退款操作使用幂等键。
- `client_secret` 可供客户端使用，但不等同服务端密钥；秘密 API Key 只能保留在服务端。
- 根据权威的 PaymentIntent、Checkout Session 或 Webhook 状态标记已支付，不能只依赖前端跳转。
- 对退款、争议、支付失败、异步支付方式和订阅生命周期事件建模。

## 输出

使用以下标题：`结论`、`证据`、`影响`、`整改`、`验证`、`未知项`。
