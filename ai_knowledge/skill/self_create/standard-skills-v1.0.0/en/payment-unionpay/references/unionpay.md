# UnionPay Reference

Official entry points:

- UnionPay Open Platform: https://open.unionpay.com/
- Cloud QuickPass open platform: https://open.95516.com/
- UnionPay merchant services: https://merchant.unionpay.com/

Implementation checklist:

- Confirm direct UnionPay route versus acquirer/aggregator route.
- Confirm certificate format, signature algorithm, and callback verification rules from the selected product docs.
- Create local order before requesting payment.
- Persist UnionPay/acquirer order IDs.
- Verify callback and compare merchant order, amount, currency, merchant ID, and status.
- Query provider for ambiguous transactions.
- Separate refund records from payment records.
- Reconcile transaction bill and settlement bill.

Common mistakes:

- Copying examples from another UnionPay product route.
- Ignoring acquirer-specific settlement and refund constraints.
- Treating successful form submission as successful payment.
- Missing certificate expiration monitoring.
