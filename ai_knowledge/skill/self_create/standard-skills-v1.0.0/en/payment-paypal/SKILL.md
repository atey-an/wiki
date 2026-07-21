---
name: payment-paypal
description: Use when integrating, designing, reviewing, debugging, or securing PayPal Checkout, Orders API, capture/authorize flows, subscriptions, refunds, disputes, webhooks, sandbox/live credentials, idempotency, reconciliation, or PayPal account onboarding.
---

# Payment PayPal

Use current PayPal developer docs before implementation. Distinguish order creation, approval, authorization, capture, refund, dispute, and webhook events.

## Start

1. Identify flow: Checkout capture, authorize/capture, subscription, vault, refund, dispute, or marketplace/partner.
2. Collect facts: client ID, environment, currency, order model, success/cancel URLs, webhook ID, capture timing, refund policy, and settlement currency.
3. Read `references/paypal.md`.
4. Keep trusted order creation, capture, refund, and webhook verification on the backend.

## Guardrails

- Do not mark paid when the buyer approves the order; mark paid after capture is completed and verified.
- Verify webhook signatures and event IDs.
- Use idempotency for create/capture/refund operations where supported.
- Compare amount, currency, merchant/payee, order ID, and capture status.
- Model disputes and chargebacks operationally.

## Output

Use these headings: `结论`, `证据`, `影响`, `整改`, `验证`, `未知项`.
