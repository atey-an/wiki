# Regression Checks

Run checks before resubmission.

## Privacy and Permission

- Re-run `mobile-privacy-audit` on source and final artifact.
- Confirm policy URL is public, current, and reachable without login.
- Confirm SDK initialization waits for consent where required.
- Confirm store privacy forms match final behavior.

## Build and Artifact

- Re-run build/sign verification for the exact artifact uploaded.
- Confirm package/bundle ID, version, signature, and target store format.
- Smoke test install, launch, login, core flows, account deletion, push/payment if present.

## Metadata and Qualification

- Compare screenshots, app name, description, category, and age rating against actual app behavior.
- Verify qualification files are current, legible, and belong to the submitting entity.

Do not resubmit until each rejected item has a pass condition and evidence reference.
