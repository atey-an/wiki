# WeChat Pay Reference

Official entry points:

- Merchant docs: https://pay.wechatpay.cn/doc/v3/merchant/
- API v3 docs: https://pay.wechatpay.cn/doc/v3/merchant/4012062520
- JSAPI: https://pay.wechatpay.cn/doc/v3/merchant/4012791855
- APP Pay: https://pay.wechatpay.cn/doc/v3/merchant/4012791864
- Native Pay: https://pay.wechatpay.cn/doc/v3/merchant/4012791862
- H5 Pay: https://pay.wechatpay.cn/doc/v3/merchant/4012791863

Implementation checklist:

- Create local order first.
- Call unified order API with server-calculated amount.
- Persist prepay/order response and provider request ID.
- Client invokes WeChat payment with backend-generated parameters.
- Callback handler verifies signature and decrypts resource.
- Query order when callback or frontend result is ambiguous.
- Refund through backend only and store refund state separately from order state.
- Download and reconcile bills.

Common mistakes:

- Trusting frontend "pay success".
- Updating paid state before signature verification.
- Using order amount from request body.
- Missing duplicate callback handling.
- Reusing merchant order numbers.
- Failing to rotate platform certificates/API v3 key when compromised.
