---
name: payment-alipay
description: Use when integrating, designing, reviewing, debugging, or securing Alipay payments in Java Spring Boot, PHP, Node.js, web, mobile, mini program, WAP, computer website, APP Pay, refunds, close order, notify_url, return_url, RSA2 signatures, reconciliation, or Alipay Open Platform setup.
---

# Payment Alipay

Use current Alipay Open Platform docs before implementation. Product availability, gateway parameters, signing rules, and console configuration are time-sensitive.

## Start

1. Identify scenario: computer website, WAP/mobile website, APP Pay, mini program, face-to-face QR, refund, close, query, or reconciliation.
2. Collect facts: app_id, merchant account, private key source, Alipay public key/certificate mode, notify URL, return URL, amount unit, order model, charset, and gateway.
3. Read `references/alipay.md`.
4. Keep payment creation and refund authority on the backend.

## Guardrails

- Verify `notify_url` signatures with the correct Alipay public key/certificate before updating state.
- Treat `return_url` as user navigation only, not payment proof.
- Verify trade number, out_trade_no, amount, seller/app identity, and trade_status.
- Implement idempotent callbacks and active query for uncertain states.
- Do not log private keys, app auth tokens, gateway responses containing secrets, or buyer personal data.

## Output

Use these headings: `结论`, `证据`, `影响`, `整改`, `验证`, `未知项`.
