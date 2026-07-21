---
name: payment-unionpay
description: Use when integrating, designing, reviewing, debugging, or securing UnionPay, China UnionPay, Cloud QuickPass, UnionPay online payment, QR payment, bank card payment through UnionPay, refunds, settlement, certificates, signatures, callbacks, reconciliation, or merchant onboarding.
---

# Payment UnionPay

Use current UnionPay official platform docs and the merchant's acquiring agreement before implementation. UnionPay products and gateway routes vary by acquiring institution.

## Start

1. Identify product route: UnionPay online gateway, UnionPay QR, Cloud QuickPass, bank card acquiring, app payment, or aggregator-provided UnionPay.
2. Collect facts: merchant ID, terminal ID, acquirer, certificate mode, environment, callback URL, settlement account, currency, and supported card/wallet routes.
3. Read `references/unionpay.md`.
4. Confirm whether the project integrates UnionPay directly or through an acquiring/aggregator provider.

## Guardrails

- Verify response/callback signatures before state changes.
- Treat acquirer settlement rules, clearing cycle, refund limits, and dispute rules as contract-specific.
- Store certificate private keys and passwords outside the repository.
- Reconcile gateway transactions with UnionPay/acquirer settlement files.
- Do not collapse UnionPay, bank card acquiring, and Cloud QuickPass into one unverified API path.

## Output

Use these headings: `结论`, `证据`, `影响`, `整改`, `验证`, `未知项`.
