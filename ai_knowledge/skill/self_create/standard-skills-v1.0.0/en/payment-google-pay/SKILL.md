---
name: payment-google-pay
description: Use when integrating, designing, reviewing, debugging, or securing Google Pay on Android or web, including payment data requests, gateway tokens, direct tokenization, merchant IDs, supported networks, PSP/acquirer processing, refunds, callbacks, and transaction verification.
---

# Payment Google Pay

Google Pay is usually a wallet/tokenization method. Confirm the gateway, PSP, or acquirer that will process the payment token.

## Start

1. Identify platform: Android app, web, or hybrid.
2. Identify processing route: gateway tokenization, direct tokenization, Stripe, Adyen, Braintree, PayPal, or bank acquirer.
3. Collect facts: merchant ID, environment, allowed card networks, auth methods, tokenization specification, country/currency, order model, and refund path.
4. Read `references/google-pay.md`.

## Guardrails

- Do not mark paid from client token generation alone.
- Backend must verify processor/acquirer result and webhook.
- Keep gateway credentials and private keys out of source control.
- Test supported country/currency/network combinations.
- Treat direct tokenization as higher security responsibility than gateway tokenization.

## Output

Use these headings: `结论`, `证据`, `影响`, `整改`, `验证`, `未知项`.
