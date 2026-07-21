---
name: payment-bank-transfer
description: Use when designing, reviewing, debugging, or securing bank transfer, offline remittance, wire transfer, virtual account, corporate transfer, manual payment confirmation, receivable matching, payment proof upload, reconciliation, settlement, or non-real-time payment workflows.
---

# Payment Bank Transfer

Use this for non-real-time or semi-automated bank transfer flows. Treat transfer evidence as receivable matching, not instant payment confirmation.

## Start

1. Identify flow: offline bank transfer, wire transfer, virtual account, corporate remittance, manual proof upload, or bank statement import.
2. Collect facts: receiving account, currency, order amount, unique reference, allowed over/under payment tolerance, statement source, matching rules, and finance approval workflow.
3. Read `references/bank-transfer.md`.
4. Separate user-uploaded proof from actual bank receipt evidence.

## Guardrails

- Do not mark paid from screenshot/uploaded proof alone unless the business explicitly accepts manual risk.
- Use unique transfer reference, virtual account, or exact amount matching to reduce manual work.
- Support partial match, overpayment, underpayment, duplicate transfer, chargeback/reversal, and delayed settlement.
- Keep bank account data and payer information protected.
- Maintain audit trail for manual confirmation and reversal.

## Output

Use these headings: `结论`, `证据`, `影响`, `整改`, `验证`, `未知项`.
