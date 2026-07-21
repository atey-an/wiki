---
name: payment-card-acquiring
description: Use when integrating, designing, reviewing, debugging, or securing bank card acquiring, credit card, debit card, tokenized card payments, 3-D Secure, saved cards, card refunds, chargebacks, PCI DSS scope, fraud checks, settlement, or acquiring gateways in backend systems.
---

# Payment Card Acquiring

Use this for direct bank-card acquiring or provider-based card payments. Prefer hosted fields, hosted checkout, network tokenization, or provider SDKs that reduce PCI DSS scope.

## Start

1. Identify card model: hosted checkout, hosted fields, tokenized card, direct PAN handling, recurring/off-session, card-present, or card-not-present.
2. Collect facts: acquirer/PSP, merchant category, regions, currencies, 3-D Secure/SCA needs, token storage, refund/chargeback workflow, settlement files, and PCI responsibilities.
3. Read `references/card-acquiring.md`.
4. Refuse designs that store raw card numbers, CVV, or magnetic stripe data unless PCI scope and controls are explicitly established.

## Guardrails

- Never log PAN, CVV, full track data, card security code, or authentication credentials.
- Use integer minor units or decimal strings; never floating point for money.
- Implement idempotency for authorization, capture, refund, and webhook handling.
- Model authorization and capture separately when the business ships later.
- Account for chargebacks, disputes, reversals, partial captures, partial refunds, and settlement delays.

## Output

Use these headings: `结论`, `证据`, `影响`, `整改`, `验证`, `未知项`.
