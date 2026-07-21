---
name: mobile-review-fix
description: Use when diagnosing, remediating, or replying to mobile app review rejections from Apple App Store, Google Play, Huawei, Xiaomi, OPPO, vivo, Honor, Tencent MyApp, or other stores, especially privacy, permission, SDK, metadata, qualification, account, quality, and reviewer-communication issues.
---

# Mobile Review Fix

Turn a rejection into an evidence-backed remediation plan. Do not guess the cause, conceal behavior, forge evidence, or resubmit without regression checks.

## Start

1. Preserve the raw rejection outside release state. In working notes, keep a restricted evidence reference, store, version/build, submission time, reviewer screenshots, and a sanitized excerpt.
2. Classify the rejection using `references/classification.md`.
3. Build this chain before recommending changes:

`原文 -> 规则来源 -> 证据 -> 根因 -> 改动 -> 回归 -> 回复`

4. For privacy/permission/SDK rejections, use `mobile-privacy-audit`. For build/sign/artifact rejections, use `uniapp-build-sign`. For listing/material issues, use `mobile-store-submit`.
5. Verify current official source for the store rule before writing the final reviewer reply.

## Guardrails

- Wording-only fixes are invalid when behavior, SDK timing, permission declaration, package evidence, or account flow is the root cause.
- Never advise hiding permissions, delaying detection only for review, disabling reviewer access, or submitting false screenshots/qualifications.
- Assign confidence: high only when rule source, artifact/source evidence, and regression proof align.
- Keep separate statuses for fixed locally, uploaded, submitted, approved, rollout, and public availability.

## Output

Use these headings in order:

1. `结论`: rejection class, confidence, and current version status.
2. `证据`: rejection evidence, official source, project/artifact evidence, and timestamps.
3. `影响`: affected stores, versions, features, users, and release gates.
4. `整改`: exact code/config/policy/metadata/qualification/reply changes.
5. `验证`: regression steps and pass evidence.
6. `未知项`: missing reviewer facts, console state, credentials, or legal/business facts.

Use `references/response-template.md` for the reviewer reply and `references/regression-checks.md` before any resubmission.
