# Apple Pay Reference

Official entry points:

- Apple Pay developer overview: https://developer.apple.com/apple-pay/
- Apple Pay on the Web: https://developer.apple.com/documentation/applepayontheweb
- PassKit Apple Pay: https://developer.apple.com/documentation/passkit/apple_pay

Implementation checklist:

- Configure merchant ID and capabilities.
- Verify domains for web.
- Use Apple Pay JS or PassKit according to platform.
- Send payment token to backend/PSP over TLS.
- Process token through the configured PSP/acquirer.
- Mark payment successful only after processor/acquirer confirmation.
- Handle refunds through PSP/acquirer and reconcile settlement.

Common mistakes:

- Assuming Apple Pay replaces PSP/acquirer integration.
- Not verifying web domain.
- Marking paid from client authorization only.
- Not testing device, region, supported cards, and currency combinations.
