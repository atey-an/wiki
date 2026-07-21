# Google Pay Reference

Official entry points:

- Google Pay API: https://developers.google.com/pay/api
- Web integration: https://developers.google.com/pay/api/web
- Android integration: https://developers.google.com/pay/api/android

Implementation checklist:

- Configure payment data request.
- Choose gateway or direct tokenization.
- Send token/payment data to backend or PSP.
- Confirm charge result through PSP/acquirer.
- Implement webhook verification and idempotent state updates.
- Handle refunds and reconciliation through the PSP/acquirer.

Common mistakes:

- Treating a returned payment token as captured funds.
- Using test environment merchant settings in production.
- Missing gateway-specific tokenization parameters.
- Ignoring country/currency/card-network support.
