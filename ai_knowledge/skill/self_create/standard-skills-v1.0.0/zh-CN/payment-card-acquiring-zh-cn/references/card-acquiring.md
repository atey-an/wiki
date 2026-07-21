# 银行卡收单参考

官方/参考入口：

- PCI 安全标准委员会：https://www.pcisecuritystandards.org/
- EMV 3-D Secure 概览：https://www.emvco.com/emv-technologies/3d-secure/
- Visa Developer: https://developer.visa.com/
- Mastercard Developers: https://developer.mastercard.com/

实施清单：

- 明确选择 PCI 范围。托管收银台/字段可减少直接处理卡数据的责任。
- 调用服务商前创建本地支付意图或订单。
- 履约延迟时使用授权/请款模式。
- 标记已支付前验证 Webhook 签名和服务商状态。
- 保存卡组织/服务商令牌，不保存原始卡数据。
- 实现争议和拒付完整生命周期。
- 核对授权、请款、退款、手续费和结算报告。

常见错误：

- 保存 CVV 或完整卡号。
- 忽略适用地区的 3-D Secure/SCA 规则。
- 需要请款时却在授权成功后直接标记已支付。
- 缺少部分请款/部分退款状态。
- 未设计拒付处理流程。
