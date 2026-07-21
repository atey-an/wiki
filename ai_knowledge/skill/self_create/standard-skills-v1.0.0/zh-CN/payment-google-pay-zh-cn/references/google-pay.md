# Google Pay 参考

官方入口：

- Google Pay API: https://developers.google.com/pay/api
- Web integration: https://developers.google.com/pay/api/web
- Android integration: https://developers.google.com/pay/api/android

实施清单：

- 配置支付数据请求。
- 选择网关令牌化或直接令牌化。
- 将令牌/支付数据发送到后端或 PSP。
- 通过 PSP/收单机构确认扣款结果。
- 实现 Webhook 验证和幂等状态更新。
- 通过 PSP/收单机构处理退款和对账。

常见错误：

- 将返回的支付令牌视为已完成扣款。
- 在生产环境使用测试商户配置。
- 缺少网关特定的令牌化参数。
- 忽略国家、币种或卡组织支持范围。
