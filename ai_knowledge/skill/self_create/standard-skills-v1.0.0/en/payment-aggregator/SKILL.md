---
name: payment-aggregator
description: Use when integrating, designing, reviewing, debugging, or securing aggregator payment providers, acquiring platforms, unified payment gateways, multi-channel routing, WeChat/Alipay/UnionPay aggregation, split settlement, sub-merchant onboarding, callbacks, refunds, reconciliation, or settlement reports.
---

# Payment Aggregator

Use this when a project connects to one provider that wraps multiple payment rails. The aggregator simplifies entry but does not remove the need to understand the underlying channel behavior.

## Start

1. Identify provider, contract party, acquiring mode, supported channels, merchant/sub-merchant model, settlement entity, and funds flow.
2. Collect facts: merchant ID, app/channel IDs, callback URL, signing mode, refund rules, split-settlement rules, bill format, and supported terminal scenarios.
3. Read `references/aggregator.md`.
4. Confirm whether funds pass through the provider, a licensed acquirer, or direct platform settlement.

## Guardrails

- Verify aggregator callback signatures and underlying channel status before state changes.
- Preserve underlying transaction IDs, not only aggregator order IDs.
- Do not assume WeChat, Alipay, UnionPay, and card payments share the same refund, close, timeout, or settlement rules.
- Validate sub-merchant onboarding, settlement account, split ratio, invoice, and qualification requirements.
- Reconcile aggregator bill against local orders and, when available, underlying channel/acquirer bills.

## Output

Use these headings: `结论`, `证据`, `影响`, `整改`, `验证`, `未知项`.
