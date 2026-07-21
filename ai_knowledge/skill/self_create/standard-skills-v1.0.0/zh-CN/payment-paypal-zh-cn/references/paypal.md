# PayPal 参考

官方入口：

- PayPal Developer: https://developer.paypal.com/
- Checkout integration: https://developer.paypal.com/docs/checkout/
- Orders API: https://developer.paypal.com/docs/api/orders/v2/
- Webhooks: https://developer.paypal.com/api/rest/webhooks/

实施清单：

- 使用服务端金额在后端创建订单。
- 买家通过 PayPal 界面批准订单。
- 在后端对订单请款。
- 验证请款结果。
- 验证 Webhook 并幂等更新状态。
- 通过后端实现退款。
- 核对 PayPal 报表并处理争议。

常见错误：

- 在批准而非请款完成时标记已支付。
- 缺少 Webhook 验证。
- 混用沙箱和生产凭据。
- 未处理待定或被拒绝的请款。
