# Apple Pay 参考

官方入口：

- Apple Pay developer overview: https://developer.apple.com/apple-pay/
- Apple Pay on the Web: https://developer.apple.com/documentation/applepayontheweb
- PassKit Apple Pay: https://developer.apple.com/documentation/passkit/apple_pay

实施清单：

- 配置商户标识和能力。
- Web 场景验证域名。
- 根据平台使用 Apple Pay JS 或 PassKit。
- 通过 TLS 将支付令牌发送到后端/PSP。
- 通过已配置的 PSP/收单机构处理令牌。
- 仅在处理商/收单机构确认后标记支付成功。
- 通过 PSP/收单机构处理退款并核对结算。

常见错误：

- 认为 Apple Pay 可以替代 PSP/收单集成。
- 未验证 Web 域名。
- 仅凭客户端授权就标记已支付。
- 未测试设备、地区、支持的卡片和币种组合。
