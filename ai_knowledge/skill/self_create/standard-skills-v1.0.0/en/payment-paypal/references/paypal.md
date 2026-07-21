# PayPal Reference

Official entry points:

- PayPal Developer: https://developer.paypal.com/
- Checkout integration: https://developer.paypal.com/docs/checkout/
- Orders API: https://developer.paypal.com/docs/api/orders/v2/
- Webhooks: https://developer.paypal.com/api/rest/webhooks/

Implementation checklist:

- Create order on backend with server amount.
- Buyer approves order through PayPal UI.
- Capture order on backend.
- Verify capture result.
- Verify webhooks and update state idempotently.
- Implement refunds through backend.
- Reconcile PayPal reports and handle disputes.

Common mistakes:

- Marking paid on approval rather than capture.
- Missing webhook verification.
- Mixing sandbox and live credentials.
- Not handling pending or declined captures.
