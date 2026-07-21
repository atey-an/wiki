# Stripe Reference

Official entry points:

- Stripe docs: https://docs.stripe.com/
- Checkout: https://docs.stripe.com/payments/checkout
- PaymentIntents: https://docs.stripe.com/payments/payment-intents
- Webhooks: https://docs.stripe.com/webhooks
- Billing: https://docs.stripe.com/billing
- Connect: https://docs.stripe.com/connect

Implementation checklist:

- Choose Checkout, PaymentIntents, or Billing explicitly.
- Create payment/session on backend using server-calculated amount.
- Redirect or confirm payment on client.
- Verify webhook signature.
- Update order state idempotently from authoritative events.
- Store Stripe IDs: customer, session, payment_intent, charge, invoice, subscription as applicable.
- Implement refunds, disputes, and reconciliation reports.

Common mistakes:

- Marking paid from success URL only.
- Missing asynchronous payment states.
- Not pinning or documenting API version.
- Using floating-point money.
- Ignoring webhook event ordering and retries.
