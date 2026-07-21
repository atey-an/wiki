# Stripe 参考

官方入口：

- Stripe docs: https://docs.stripe.com/
- Checkout: https://docs.stripe.com/payments/checkout
- PaymentIntents: https://docs.stripe.com/payments/payment-intents
- Webhooks: https://docs.stripe.com/webhooks
- Billing: https://docs.stripe.com/billing
- Connect: https://docs.stripe.com/connect

实施清单：

- 明确选择 Checkout、PaymentIntents 或 Billing。
- 使用服务端计算金额在后端创建支付或会话。
- 在客户端跳转或确认支付。
- 验证 Webhook 签名。
- 根据权威事件幂等更新订单状态。
- 按需保存 Stripe 标识：customer、session、payment_intent、charge、invoice、subscription。
- 实现退款、争议和对账报表。

常见错误：

- 仅凭成功地址标记已支付。
- 缺少异步支付状态。
- 未固定或记录 API 版本。
- 使用浮点数表示金额。
- 忽略 Webhook 事件顺序和重试。
