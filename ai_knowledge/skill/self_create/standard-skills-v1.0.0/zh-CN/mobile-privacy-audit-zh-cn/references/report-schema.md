# 报告结构

面向人员的隐私审计报告使用此结构。

## 问题字段

- `id`：稳定短标识。
- `state`：aligned、used-undisclosed、used-undeclared、declared-unused 或 manual-review。
- `data_type`：位置、相机、麦克风、通讯录、设备、SDK、包体或自定义。
- `platforms`：Android、iOS、HarmonyOS 或特定商店。
- `evidence`：源码文件/行、Manifest 键、包体成员、政策片段引用、官方来源 URL/日期。
- `impact`：可能的审核门禁或用户风险。
- `fix`：代码/配置/政策/商店表单操作。
- `verify`：命令、包体检查、动态测试或审核证据。
- `confidence`：高、中、低。

## 严重级别

高：used-undisclosed、used-undeclared、同意前初始化 SDK、最终包体与政策矛盾。

中：declared-unused、政策用途不完整、SDK 行为未知。

低：不影响当前行为，但应在提交前清理的文档缺口。
