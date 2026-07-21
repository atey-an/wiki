# Release State Handoff

Read this compact contract for every release task. Read [release-state-schema.md](release-state-schema.md) only to create, update, or validate a state file.

## Handoff Contract

- Keep one state per confirmed release line. Update only from evidence and use ISO 8601 timestamps with an offset.
- Keep every entity ID stable and unique. Preserve version, artifact, submission, rejection, blocker, unknown, evidence, and action history across updates.
- Record an absent or unverified fact as `unknown` and add a stable entry to `unknowns` when it gates a decision.
- Keep credentials and verbatim rejection messages out of state. A raw rejection message is restricted evidence; state contains only its sanitized `redacted_excerpt`, cryptographic `raw_message_hash`, and evidence references.
- Resolve every `*_ref`, `*_refs`, blocker `scope`, and action prerequisite to a stable entity or evidence ID in the same state unless the schema explicitly permits an external reference.

## Deterministic Location

Store state at `<project-root>/.codex/releases/<release-line-id>.yaml`.

Confirm `release_line_id` before the first create. Use an evidenced, caller-confirmed ID when supplied. Otherwise default to the evidenced application ID plus marketing version (`identifiers_versions[].version_name`), joined with `-`: lowercase it, replace characters outside `[a-z0-9._-]` with `-`, collapse repeated `-`, and trim leading or trailing `-`. If either value is unknown or multiple candidates conflict, block creation until the ID is confirmed. Once confirmed, never recompute or rename it during updates.

- **Create:** Read the full schema, verify the deterministic file does not exist, initialize only evidenced facts, validate references, create the parent directory if writable, and write the file. Set `persistence.status` to `confirmed` only after the write succeeds.
- **Update:** Read the existing deterministic file first, retain its `release_line_id` and stable IDs, merge only evidenced changes without deleting history, refresh `updated_at`, validate, and replace that file.
- **Validate:** Read the full schema and check enums, required fields, ID uniqueness, reference resolution, rejection redaction, and deterministic path agreement without changing state.
- **Read-only root:** Do not choose another location silently. Return the complete state as a YAML response artifact with `persistence.status: unknown` and the deterministic `persistence.expected_locator`; add an unknown that persistence still needs confirmation.

## Status Vocabulary

Keep independent axes:

- `task_status`: `unknown`, `not_started`, `in_progress`, `blocked`, or `task_complete`.
- `release_status`: `unknown`, `not_submitted`, `submitted`, `approved`, `rolling_out`, `publicly_available`, or `rejected`.
- `privacy_state.outcome`: `unknown`, `ready`, `not_ready`, or `blocked`.
- `persistence.status`: `confirmed` or `unknown`.

`task_complete` never implies `submitted`; `submitted` never implies `approved`; `approved` never implies rollout or public availability.
