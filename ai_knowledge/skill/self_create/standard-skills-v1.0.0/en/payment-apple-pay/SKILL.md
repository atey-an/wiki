---
name: payment-apple-pay
description: Use when integrating, designing, reviewing, debugging, or securing Apple Pay on iOS, web, or merchant backend flows, including merchant validation, payment tokens, supported networks, domain verification, certificates, PSP/acquirer processing, refunds, and transaction verification.
---

# Payment Apple Pay

Apple Pay is a wallet/tokenization method, not usually a standalone merchant settlement system. Confirm the processor/acquirer that will decrypt or process Apple Pay tokens.

## Start

1. Identify platform: iOS app, web, or in-app browser.
2. Identify processor/acquirer: Stripe, Adyen, Braintree, PayPal, bank acquirer, or direct Apple Pay processing.
3. Collect facts: merchant ID, domain verification, merchant validation URL, supported networks, country/currency, PSP token flow, refund flow, and order model.
4. Read `references/apple-pay.md`.

## Guardrails

- Do not treat Apple Pay authorization UI as final payment settlement.
- Backend must create and validate the order amount.
- Verify PSP/acquirer result and webhooks before marking paid.
- Keep merchant identity certificates and private keys out of source control.
- Validate domain and merchant session for Apple Pay on the web.

## Output

Use these headings: `结论`, `证据`, `影响`, `整改`, `验证`, `未知项`.
