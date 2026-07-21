# SDK Consent Timing

Use this when third-party SDKs, analytics, crash, push, ads, map, social login, or payment libraries appear.

## Review Rules

- Identify SDK package, vendor, purpose, data types, initialization file/line, and privacy policy disclosure.
- Check whether initialization or data upload occurs before the user accepts privacy terms.
- Check whether SDK collection can be disabled before consent and enabled after consent.
- Treat obfuscated jars, dynamic config, webviews, hot updates, and server-side enrichment as `manual-review`.

## Evidence to Request

- Startup screen flow or recording.
- Network capture before and after consent.
- SDK vendor privacy documentation with source date.
- Code path showing delayed initialization or gating.

Do not solve SDK privacy rejection by only editing policy text when code initializes before consent.
