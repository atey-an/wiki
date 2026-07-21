# 发布状态交接

每个发布任务都阅读此精简契约。仅在创建、更新或校验状态文件时阅读 [release-state-schema.md](release-state-schema.md)。

## 交接契约

- 每条已确认发布线保留一份状态。只根据证据更新，并使用带时区偏移的 ISO 8601 时间戳。
- 每个实体 ID 保持稳定且唯一。跨更新保留版本、包体、提交、驳回、阻塞、未知、证据和操作历史。
- 缺失或未验证的事实记录为 `unknown`；该事实阻塞决策时，在 `unknowns` 中增加稳定记录。
- 凭据和逐字驳回消息不得进入状态。原始驳回消息属于受限证据；状态只保存脱敏 `redacted_excerpt`、加密 `raw_message_hash` 和证据引用。
- 除非 Schema 明确允许外部引用，否则每个 `*_ref`、`*_refs`、阻塞项 `scope` 和操作前置条件都必须解析到同一状态中的稳定实体或证据 ID。

## 确定性位置

将状态存储在 `<project-root>/.codex/releases/<release-line-id>.yaml`。

首次创建前确认 `release_line_id`。优先使用有证据且调用方确认的 ID；否则默认由有证据的应用 ID 和市场版本号（`identifiers_versions[].version_name`）用 `-` 连接：转为小写，将 `[a-z0-9._-]` 之外字符替换为 `-`，合并重复 `-` 并移除首尾 `-`。任一值未知或候选冲突时，在确认 ID 前阻止创建。确认后，更新期间不得重新计算或改名。

- **创建：** 阅读完整 Schema，确认确定性文件不存在，只初始化有证据的事实，校验引用；父目录可写时创建并写入。仅在写入成功后将 `persistence.status` 设为 `confirmed`。
- **更新：** 先读取现有确定性文件，保留其 `release_line_id` 和稳定 ID，只合并有证据的改动且不删除历史，刷新 `updated_at`，校验后替换该文件。
- **校验：** 阅读完整 Schema，检查枚举、必填字段、ID 唯一性、引用解析、驳回脱敏和确定性路径一致性，不更改状态。
- **根目录只读：** 不得静默选择其他位置。将完整状态作为 YAML 响应产物返回，设置 `persistence.status: unknown` 和确定的 `persistence.expected_locator`，并增加“持久化仍待确认”的未知项。

## 状态词汇

保持以下状态轴相互独立：

- `task_status`: `unknown`, `not_started`, `in_progress`, `blocked`, or `task_complete`.
- `release_status`: `unknown`, `not_submitted`, `submitted`, `approved`, `rolling_out`, `publicly_available`, or `rejected`.
- `privacy_state.outcome`: `unknown`, `ready`, `not_ready`, or `blocked`.
- `persistence.status`: `confirmed` or `unknown`.

`task_complete` 不代表 `submitted`；`submitted` 不代表 `approved`；`approved` 不代表已开始发布或已公开可用。
