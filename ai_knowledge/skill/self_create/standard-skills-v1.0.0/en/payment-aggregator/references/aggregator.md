# Aggregator Payment Reference

Common providers include domestic acquiring platforms, SaaS payment middle platforms, and international PSP routing layers. Rules are provider-specific; read the selected provider's current docs and contract.

Implementation checklist:

- Identify whether the provider is a licensed acquirer, technical service provider, or payment facilitator.
- Map each requested business scenario to an underlying channel.
- Store provider order ID and underlying channel transaction ID.
- Design channel-specific states even if the API is unified.
- Verify callback signature and event idempotency.
- Implement refund and reconciliation per channel.
- For split settlement, verify sub-merchant onboarding, contract, settlement account, split ratio, fee handling, and refund reversal rules.

Common mistakes:

- Treating aggregated payment as one universal channel.
- Losing underlying channel IDs.
- Ignoring provider settlement and fee rules.
- Missing sub-merchant compliance and qualification requirements.
- Assuming aggregator success means channel settlement is complete.
