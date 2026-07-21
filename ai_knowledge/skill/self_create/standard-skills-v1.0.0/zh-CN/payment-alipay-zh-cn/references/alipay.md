# 支付宝参考

官方入口：

- 开放平台文档：https://opendocs.alipay.com/
- 电脑网站支付：https://opendocs.alipay.com/open/270
- 手机网站支付：https://opendocs.alipay.com/open/203
- APP 支付：https://opendocs.alipay.com/open/204
- 当面付：https://opendocs.alipay.com/open/194

实施清单：

- 先创建本地订单。
- 在后端使用服务端计算的金额构建请求。
- 按官方文档使用 RSA2 或证书模式签名。
- 通过 `notify_url` 执行权威状态变更。
- `return_url` 仅用于将用户跳转到结果页。
- 回调延迟或前端状态不明确时主动查询支付宝订单。
- 安全保存支付宝交易号、在许可范围内的买家标识以及原始通知证据。
- 使用支付宝账单完成对账。

常见错误：

- 将 `return_url` 当作支付成功凭证。
- 回调缺少幂等处理。
- 使用浮点数比较金额，而不是整数分或十进制字符串。
- 证书模式下使用了错误的公钥。
- 未在适用场景区分 `TRADE_SUCCESS` 与 `TRADE_FINISHED`。
