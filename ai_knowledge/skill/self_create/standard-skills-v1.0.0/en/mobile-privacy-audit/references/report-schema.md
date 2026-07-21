# Report Schema

Use this structure for human-facing privacy audit reports.

## Finding Fields

- `id`: stable short id.
- `state`: aligned, used-undisclosed, used-undeclared, declared-unused, or manual-review.
- `data_type`: location, camera, microphone, contacts, device, SDK, artifact, or custom.
- `platforms`: Android, iOS, HarmonyOS, or store-specific.
- `evidence`: source file/line, manifest key, artifact member, policy snippet reference, official source URL/date.
- `impact`: likely review gate or user-facing risk.
- `fix`: code/config/policy/store-form action.
- `verify`: command, artifact inspection, dynamic test, or reviewer evidence.
- `confidence`: high, medium, low.

## Severity

High: used-undisclosed, used-undeclared, SDK before consent, final artifact contradicts policy.

Medium: declared-unused, incomplete policy purpose, unknown SDK behavior.

Low: documentation gaps that do not affect current behavior but should be cleaned before submission.
