# Card Acquiring Reference

Official/reference entry points:

- PCI Security Standards Council: https://www.pcisecuritystandards.org/
- EMV 3-D Secure overview: https://www.emvco.com/emv-technologies/3d-secure/
- Visa Developer: https://developer.visa.com/
- Mastercard Developers: https://developer.mastercard.com/

Implementation checklist:

- Choose PCI scope intentionally. Hosted checkout/fields reduce direct card-data handling.
- Create local payment intent/order before provider call.
- Use authorization/capture when fulfillment is delayed.
- Verify webhook signatures and provider state before marking paid.
- Store network/provider token, not raw card data.
- Implement dispute and chargeback lifecycle.
- Reconcile authorization, capture, refund, fee, and settlement reports.

Common mistakes:

- Storing CVV or full card number.
- Ignoring 3-D Secure/SCA rules for supported regions.
- Marking paid on authorization when capture is required.
- Missing partial capture/refund states.
- Not designing chargeback operations.
