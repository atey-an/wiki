# Alipay Reference

Official entry points:

- Open Platform docs: https://opendocs.alipay.com/
- Computer website pay: https://opendocs.alipay.com/open/270
- Mobile website pay: https://opendocs.alipay.com/open/203
- APP Pay: https://opendocs.alipay.com/open/204
- Face-to-face pay: https://opendocs.alipay.com/open/194

Implementation checklist:

- Create local order first.
- Build request on backend with server-calculated amount.
- Sign request using RSA2/certificate mode according to official docs.
- Use `notify_url` for authoritative state changes.
- Use `return_url` only to redirect the user to a result page.
- Query Alipay when callback is delayed or frontend state is unclear.
- Store Alipay trade number, buyer ID when allowed, and raw notification evidence safely.
- Run reconciliation against Alipay bills.

Common mistakes:

- Treating `return_url` as success proof.
- Missing callback idempotency.
- Comparing amount as floating point instead of integer cents/decimal string.
- Using wrong public key in certificate mode.
- Not handling `TRADE_SUCCESS` and `TRADE_FINISHED` distinctions where applicable.
