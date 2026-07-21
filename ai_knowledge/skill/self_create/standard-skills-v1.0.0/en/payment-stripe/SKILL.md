---
name: payment-stripe
description: Use when integrating, designing, reviewing, debugging, or securing Stripe Checkout, PaymentIntents, SetupIntents, subscriptions, invoices, refunds, disputes, webhooks, idempotency keys, Connect, saved payment methods, or card and wallet payments through Stripe.
---

# Payment Stripe

Use current Stripe docs and API version behavior before implementation. Stripe supports multiple products; choose the simplest product that fits the business model.

## Start

1. Identify product: Checkout, PaymentIntents, SetupIntents, Billing/subscriptions, invoices, Connect, refunds, or disputes.
2. Collect facts: account mode, API version, currency, capture method, customer model, payment methods, webhook endpoint secret, idempotency strategy, and tax/invoice needs.
3. Read `references/stripe.md`.
4. Prefer Stripe Checkout unless the business needs custom payment UI.

## Guardrails

- Verify webhook signatures with the endpoint secret before state changes.
- Use idempotency keys for create/capture/refund operations.
- Treat `client_secret` as client-usable but not server secret; keep secret API keys server-only.
- Mark paid from authoritative PaymentIntent/Checkout Session/webhook state, not only frontend redirect.
- Model refunds, disputes, failed payments, asynchronous methods, and subscription lifecycle events.

## Output

Use these headings: `结论`, `证据`, `影响`, `整改`, `验证`, `未知项`.
