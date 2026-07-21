# Release State Schema

Use this full reference only when creating, updating, or validating the deterministic state described in [release-state.md](release-state.md).

## Contents

- [Schema](#schema)
- [Example](#example)
- [Common Mistakes](#common-mistakes)

## Schema

The notation below describes required fields and accepted values. Use the literal enum value `unknown` only when a fact is not evidenced; add an `unknowns` record when that fact gates a decision.

```text
schema_version: integer
release_line_id: stable confirmed release-line ID
updated_at: ISO 8601 timestamp with offset
persistence:
  status: confirmed | unknown
  expected_locator: safe absolute path
  evidence_refs: list of evidence IDs
project:
  identity:
    name: string
    root: absolute path
    repository: URL | unknown
    manifest: safe path | unknown
  framework: uni-app | uni-app-x | unknown
  framework_evidence_ref: evidence ID | unknown
targets:
  - id: stable target ID
    selected: boolean
    task_status: task status
    release_status: release status
stores:
  - id: stable store ID
    target: target ID
    regions: list of region IDs
    channel: production | staged | testing | another explicit channel
identifiers_versions:
  - id: stable version ID
    target: target ID
    store: store ID | not_applicable
    application_id: string | unknown
    version_name: marketing version string | unknown
    build_number: string | unknown
    evidence_refs: list of evidence IDs
artifacts:
  - id: stable artifact ID
    target: target ID
    version_ref: version ID
    kind: explicit artifact format
    locator: safe path | URL
    checksum: digest | unknown
    signing_state: signed | unsigned | unknown
    created_at: ISO 8601 timestamp | unknown
    evidence_refs: list of evidence IDs
privacy_state:
  outcome: unknown | ready | not_ready | blocked
  task_status: task status
  assessed_at: ISO 8601 timestamp | unknown
  finding_refs: list of stable finding IDs
  evidence_refs: list of evidence IDs
submissions:
  - id: stable submission ID
    target: target ID
    store: store ID
    version_ref: version ID
    artifact_refs: list of artifact IDs
    version_name: marketing version string
    build_number: string
    task_status: task status
    release_status: release status
    submitted_at: ISO 8601 timestamp | unknown
    approved_at: ISO 8601 timestamp | unknown
    rollout_started_at: ISO 8601 timestamp | unknown
    publicly_available_at: ISO 8601 timestamp | unknown
    evidence_refs: list of evidence IDs
rejection_cases:
  - id: stable case ID
    submission_id: submission ID
    received_at: ISO 8601 timestamp
    redacted_excerpt: sanitized non-sensitive excerpt | unknown
    raw_message_hash: cryptographic digest | unknown
    task_status: task status
    resolution_summary: string | unknown
    evidence_refs: list of evidence IDs for restricted raw message and case facts
evidence:
  - id: stable evidence ID
    kind: local_file | command_output | console_record | receipt | official_source | review_message
    title: concise source title | unknown
    locator: safe path | URL | console record ID | receipt reference
    captured_at: ISO 8601 timestamp
    source_updated_at: ISO 8601 timestamp | unknown
    freshness_checked_at: ISO 8601 timestamp | not_applicable
    note: concise non-sensitive observation
blockers:
  - id: stable blocker ID
    scope: any stable entity ID in this state
    reason: evidenced reason
    evidence_refs: list of evidence IDs
unknowns:
  - id: stable unknown ID
    field: schema path
    question: fact needed
    needed_for: decision or action it gates
next_actions:
  - id: stable action ID
    stage: build | privacy | submit | review_fix | verify
    action: concrete next step
    owner: role | unknown
    prerequisites: list of stable entity or action IDs
    done_when: observable evidence condition
    task_status: task status
```

`version_ref` is authoritative for artifact and submission identity. Any denormalized submission `version_name` and `build_number` must match that version record. Never put raw rejection text in `redacted_excerpt`, `resolution_summary`, evidence `note`, or any other state field.

## Example

```yaml
schema_version: 2
release_line_id: "com.example.member-3.4.0"
updated_at: "2026-07-14T09:30:00+08:00"
persistence:
  status: "confirmed"
  expected_locator: "D:/work/member-app/.codex/releases/com.example.member-3.4.0.yaml"
  evidence_refs: ["ev-state-file"]
project:
  identity:
    name: "会员通"
    root: "D:/work/member-app"
    repository: "unknown"
    manifest: "D:/work/member-app/src/manifest.json"
  framework: "uni-app"
  framework_evidence_ref: "ev-manifest"
targets:
  - id: "ios"
    selected: true
    task_status: "task_complete"
    release_status: "rejected"
stores:
  - id: "apple-app-store"
    target: "ios"
    regions: ["CN"]
    channel: "production"
identifiers_versions:
  - id: "version-ios-3.4.0-108"
    target: "ios"
    store: "apple-app-store"
    application_id: "com.example.member"
    version_name: "3.4.0"
    build_number: "108"
    evidence_refs: ["ev-manifest", "ev-receipt"]
artifacts:
  - id: "artifact-ios-108"
    target: "ios"
    version_ref: "version-ios-3.4.0-108"
    kind: "ipa"
    locator: "D:/release/member-3.4.0-108.ipa"
    checksum: "sha256:6d8b709debdcc7b8bc685b84efbcc58cbf053a595a8468b9c826001bb019a34f"
    signing_state: "signed"
    created_at: "2026-07-13T18:10:00+08:00"
    evidence_refs: ["ev-artifact"]
privacy_state:
  outcome: "not_ready"
  task_status: "task_complete"
  assessed_at: "2026-07-13T15:00:00+08:00"
  finding_refs: []
  evidence_refs: ["ev-privacy"]
submissions:
  - id: "sub-ios-108"
    target: "ios"
    store: "apple-app-store"
    version_ref: "version-ios-3.4.0-108"
    artifact_refs: ["artifact-ios-108"]
    version_name: "3.4.0"
    build_number: "108"
    task_status: "task_complete"
    release_status: "rejected"
    submitted_at: "2026-07-13T19:00:00+08:00"
    approved_at: "unknown"
    rollout_started_at: "unknown"
    publicly_available_at: "unknown"
    evidence_refs: ["ev-receipt", "ev-review"]
rejection_cases:
  - id: "case-42"
    submission_id: "sub-ios-108"
    received_at: "2026-07-14T08:40:00+08:00"
    redacted_excerpt: "定位权限披露需要补充清晰度；账户和审核人员信息已移除。"
    raw_message_hash: "sha256:f78385e5748bfc538b9dd222d7458c176839d95d0951d3ae7c60b811c1f931f2"
    task_status: "in_progress"
    resolution_summary: "unknown"
    evidence_refs: ["ev-review"]
evidence:
  - id: "ev-state-file"
    kind: "local_file"
    title: "发布状态文件"
    locator: "D:/work/member-app/.codex/releases/com.example.member-3.4.0.yaml"
    captured_at: "2026-07-14T09:30:00+08:00"
    source_updated_at: "2026-07-14T09:30:00+08:00"
    freshness_checked_at: "not_applicable"
    note: "确定性状态文件已写入"
  - id: "ev-manifest"
    kind: "local_file"
    title: "uni-app 项目清单"
    locator: "D:/work/member-app/src/manifest.json"
    captured_at: "2026-07-13T14:40:00+08:00"
    source_updated_at: "2026-07-12T11:20:00+08:00"
    freshness_checked_at: "not_applicable"
    note: "项目类型、应用标识与版本来源"
  - id: "ev-artifact"
    kind: "local_file"
    title: "iOS 构建产物"
    locator: "D:/release/member-3.4.0-108.ipa"
    captured_at: "2026-07-13T18:12:00+08:00"
    source_updated_at: "2026-07-13T18:10:00+08:00"
    freshness_checked_at: "not_applicable"
    note: "构建产物与摘要记录"
  - id: "ev-receipt"
    kind: "receipt"
    title: "App Store Connect 提交回执"
    locator: "receipt:app-store-connect/sub-ios-108"
    captured_at: "2026-07-13T19:01:00+08:00"
    source_updated_at: "unknown"
    freshness_checked_at: "not_applicable"
    note: "构建 108 的提交回执"
  - id: "ev-privacy"
    kind: "local_file"
    title: "3.4.0 隐私审计"
    locator: "D:/release/privacy-audit-3.4.0.md"
    captured_at: "2026-07-13T15:00:00+08:00"
    source_updated_at: "unknown"
    freshness_checked_at: "not_applicable"
    note: "隐私审计发现仍需整改"
  - id: "ev-review"
    kind: "review_message"
    title: "App Store Connect 审查记录"
    locator: "console-record:app-store-connect/case-42"
    captured_at: "2026-07-14T08:45:00+08:00"
    source_updated_at: "unknown"
    freshness_checked_at: "not_applicable"
    note: "受限审查消息保留在控制台记录中；状态未复制正文"
blockers:
  - id: "block-42"
    scope: "case-42"
    reason: "驳回整改尚未完成复核"
    evidence_refs: ["ev-review"]
unknowns:
  - id: "unknown-owner"
    field: "next_actions[id=action-fix-42].owner"
    question: "谁负责权限用途文案整改"
    needed_for: "安排整改与复提"
next_actions:
  - id: "action-fix-42"
    stage: "review_fix"
    action: "调用 mobile-review-fix 处理 case-42"
    owner: "unknown"
    prerequisites: ["case-42"]
    done_when: "形成逐项整改与可复核证据"
    task_status: "not_started"
```

## Common Mistakes

- Writing `complete` without separating task and release status.
- Creating a state before `release_line_id` is confirmed, or renaming it during an update.
- Treating missing facts as false, passed, or not applicable.
- Storing credentials, signing material, or verbatim rejection messages instead of safe references and hashes.
- Putting private reviewer or account details in `redacted_excerpt` or evidence notes.
- Leaving dangling IDs in `version_ref`, `artifact_refs`, evidence references, blocker scope, or prerequisites.
- Recording evidence without capture and freshness timestamps or with an unsafe locator.
- Inferring approval, rollout, or public availability from a submission receipt.
- Mixing identifiers, versions, artifacts, or evidence across targets and stores.
- Treating copied or unofficial store policy as current without a fresh official source.
- Substituting or improvising a specialist procedure when the exact specialist is unavailable.
