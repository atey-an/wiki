---
name: payment-wechat-pay
description: Use when integrating, designing, reviewing, debugging, or securing WeChat Pay in Java Spring Boot, PHP, Node.js, mobile apps, mini programs, H5, Native QR, JSAPI, APP Pay, refunds, close order, certificates, signatures, callbacks, reconciliation, profit sharing, or merchant platform setup.
---

# Payment WeChat Pay

Use the current WeChat Pay official merchant docs before implementation. Treat API versions, certificate rules, product availability, and merchant-platform console settings as time-sensitive.

## Start

1. Identify scenario: JSAPI/mini program, APP Pay, H5, Native QR, payment code, refund, profit sharing, transfer, or reconciliation.
2. Collect facts: merchant ID, appid, sub-merchant mode, certificate serial number, API v3 key, notify URL, order model, currency, amount unit, and environment.
3. Read `references/wechat-pay.md`.
4. Design backend-first payment creation. Never let the client create trusted amounts, merchant order numbers, callback success, or refund authority.

## Guardrails

- Verify request signatures, callback signatures, certificate serial numbers, timestamp, nonce, and body before changing order state.
- Store secrets only in environment variables, secret managers, or protected config. Do not commit API keys, private keys, platform certificates, or merchant account credentials.
- Use idempotent state transitions: unpaid -> paying -> paid -> refunding -> refunded/closed. A callback can arrive more than once or before the frontend result.
- Compare merchant order number, transaction ID, amount, currency, appid, merchant ID, and trade state before marking paid.
- Reconcile with downloaded bills. Do not rely only on frontend success or callback success.

## Output

Use these headings: `结论`, `证据`, `影响`, `整改`, `验证`, `未知项`.
