# Rejection Classification

Classify first; do not jump to edits.

## Classes

- Privacy/permission: policy mismatch, undeclared data, sensitive permission, account deletion, SDK before consent.
- SDK/vendor: third-party SDK disclosure, data collection, crash/analytics/push/ads behavior.
- Metadata/listing: screenshots, app name, description, category, age rating, misleading content.
- Qualification: copyright, ICP, medical, finance, game, news, audio/video, telecom, business license.
- Account/access: missing test account, inaccessible paid content, login failure, deletion flow not found.
- Build/artifact: signature, version, crash, unsupported device, API level, bundle/package mismatch.
- Quality/content: crashes, spam, duplicate app, UGC moderation, prohibited content.
- Reviewer communication: unclear notes, missing reproduction steps, unresolved appeal.

For each class, identify rule source, affected evidence, root cause, remediation owner, and regression proof.
