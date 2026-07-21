# Bank Transfer Reference

Implementation checklist:

- Generate a receivable record before showing bank-transfer instructions.
- Provide unique reference code or virtual account when possible.
- Import bank statements from bank API, file upload, or finance system.
- Match by reference, amount, payer, time window, and currency.
- Route ambiguous matches to manual review.
- Record operator, evidence, timestamp, and reason for manual confirmation.
- Handle overpayment, underpayment, duplicate transfer, cancellation, and reversal.
- Reconcile receivables with bank statement and accounting ledger.

Common mistakes:

- Marking paid from uploaded screenshot only.
- No unique transfer reference.
- No manual audit trail.
- Not handling delayed arrival or duplicate remittance.
- No reversal path after mistaken manual confirmation.
