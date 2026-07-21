---
name: uniapp-release
description: Use when coordinating release readiness or status for uni-app or uni-app x projects across target builds, privacy review, app-store submission, rejection remediation, rollout, or public availability.
---

# Uni-app Release

Act as a thin release router. Keep specialist procedures in their specialist skills.

## Coordinate

1. Read [references/release-state.md](references/release-state.md) before starting or resuming work.
2. Read [references/release-state-schema.md](references/release-state-schema.md) only when creating, updating, or validating release state.
3. Inspect supplied evidence and project files before advising. Collect project identity, uni-app versus uni-app x, requested targets and stores, identifiers and versions, artifacts, privacy state, submissions, rejection cases, evidence timestamps, blockers, unknowns, and desired outcome. Ask only for missing facts that affect the current request.
4. Select only the necessary stages. Pass each specialist the relevant facts, evidence references, unknowns, and expected verification result.
5. Before invoking a specialist, verify that its exact name is available in the current skill catalog or invocation surface. If it is unavailable, record a blocker scoped to the affected stable entity ID, keep that stage unresolved, and report the missing specialist. An unavailable specialist is a blocker: do not substitute another skill or improvise its procedure.

| Needed stage | Invoke this exact specialist |
| --- | --- |
| Build, package, sign, or verify artifacts | `uniapp-build-sign` |
| Assess privacy release readiness | `mobile-privacy-audit` |
| Prepare or execute store submission | `mobile-store-submit` |
| Diagnose a rejection and prepare remediation | `mobile-review-fix` |

Do not invoke every specialist by default. Add an earlier stage only when evidence shows it is a prerequisite for the requested outcome.

## Preserve Evidence

- Never invent credentials, signing identities, artifacts, identifiers, versions, console states, receipts, approvals, rollout states, policy facts, or evidence timestamps.
- Record absent or unverified facts as unknown. Keep credential values out of the state; retain only safe references.
- Require a current official source for volatile store rules. Record its title, URL, source update date when available, and freshness-check timestamp. Treat an unverifiable or stale rule as unknown and add a verification action.
- Never store a verbatim rejection message in release state. Treat the raw message as restricted evidence retained only at its access-controlled source or artifact. In state, keep only a sanitized `redacted_excerpt`, a cryptographic `raw_message_hash`, and evidence references; do not copy reviewer, account, or other private details into notes.
- Do not upgrade a specialist's claim when synthesizing results.

## Name Release States Precisely

- **Task completion:** the requested preparation, check, or remediation work finished.
- **Submission:** the store received a version and returned traceable acknowledgment.
- **Approval:** the store explicitly approved that submitted version.
- **Rollout:** distribution for the approved version started for a defined audience or percentage.
- **Public availability:** intended users can obtain the intended version in the intended store and region.

Never infer a later state from an earlier one. Track task status separately from release status.

## Persist the Handoff

Follow the deterministic location and create/update rules in the compact contract. Confirm the stable `release_line_id` before the first write. If the project root is read-only, return the complete state as a YAML response artifact, set `persistence.status` to `unknown`, and do not silently write an alternate file.

## Normalize Results

Normalize every specialist result and the final synthesis to these headings in this order. Include each heading even when its value is `无`.

1. `结论`: State the result per target, store, and version with the precise status term.
2. `证据`: Cite artifacts, commands, receipts, console records, official sources, and timestamps.
3. `影响`: Identify affected targets, stores, versions, users, and release gates.
4. `整改`: List only necessary actions in dependency order.
5. `验证`: Define the pass condition and evidence needed for each action.
6. `未知项`: List missing facts without guessing and state why each matters.

When confirmed facts change, create or update the release state with evidence, blockers, unknowns, and next actions so another session can resume without reinterpreting `complete`. Validate it against the full schema before handoff.
