# 微信支付参考

官方入口：

- 商户文档：https://pay.wechatpay.cn/doc/v3/merchant/
- API v3 文档：https://pay.wechatpay.cn/doc/v3/merchant/4012062520
- JSAPI: https://pay.wechatpay.cn/doc/v3/merchant/4012791855
- APP Pay: https://pay.wechatpay.cn/doc/v3/merchant/4012791864
- Native Pay: https://pay.wechatpay.cn/doc/v3/merchant/4012791862
- H5 Pay: https://pay.wechatpay.cn/doc/v3/merchant/4012791863

实施清单：

- 先创建本地订单。
- 使用服务端计算的金额调用下单接口。
- 持久化预支付/下单响应和服务商请求标识。
- 客户端使用后端生成的参数调起微信支付。
- 回调处理程序验证签名并解密资源数据。
- 回调或前端结果不明确时主动查单。
- 仅允许后端发起退款，并将退款状态与订单状态分开保存。
- 下载账单并完成对账。

常见错误：

- 信任前端“支付成功”。
- 在验签前更新已支付状态。
- 使用请求正文中的订单金额。
- 未处理重复回调。
- 重复使用商户订单号。
- 平台证书或 API v3 密钥泄露后未及时轮换。
