---
name: md-skill-converter-zh-cn
description: 用于将知识库友好的纯 Markdown Skill 文档转换为可调用的标准 Codex Skill 目录，包括重建 SKILL.md frontmatter、参考资料、脚本、agents/openai.yaml 元数据、执行校验，以及安全处理从 Markdown 提取的代码块。
---

# Markdown Skill 转换器

将纯 Markdown Skill 文件转换为可调用的标准 Codex Skill。不得把纯 Markdown 文件视为已经安装的 Skill。

## 输入

需要一个符合以下结构的纯 MD Skill 文件：

- `# Pure MD Skill: <name>`
- `## Knowledge Base Metadata`
- `## Standard Skill Body`
- `## Standard Skill Metadata For Conversion`
- `## Resource Files For Conversion`
- zero or more resource sections named `### File: <relative-path>`

缺少任何必需章节时停止转换，并要求提供源文档或缺失元数据。

## 转换步骤

1. 从 `Standard Skill Metadata For Conversion` 提取 `name` 和 `description`。
2. 校验名称：只能包含小写字母、数字和连字符。
3. 选择输出目录。除非用户指定其他 Codex Skill 目录，否则默认使用 `C:\Users\Administrator\.codex\skills\<name>`。
4. 按以下精确结构创建 `SKILL.md`：

```markdown
---
name: <name>
description: <description>
---

<Standard Skill Body>
```

5. 对每个 `### File: <relative-path>` 代码块，在 Skill 目录下按其相对路径重建文件。
6. 不得在目标 Skill 目录外创建文件。资源文件名包含绝对路径、`..`、盘符前缀或用户主目录相对路径时必须拒绝。
7. 纯 MD 包含 `agents/openai.yaml` 时重建该文件。缺失时可生成最小 UI 元数据；运行时允许省略时也可不生成。
8. 纯 MD 包含脚本时，逐字保留围栏代码块中的代码。除非校验确有需要且用户允许执行，否则转换期间不得运行脚本。
9. 运行标准校验器：

```powershell
$env:PYTHONUTF8='1'
$env:PYTHONPATH='C:\Users\Administrator\Documents\Codex\2026-07-14\zai\work\skill-validator-deps'
python C:\Users\Administrator\.codex\skills\.system\skill-creator\scripts\quick_validate.py C:\Users\Administrator\.codex\skills\<name>
```

10. 报告转换后的路径、校验结果，以及任何被省略或阻止的资源。

## 安全规则

- 不得推测缺失的密钥、API Key、签名密码、商户凭据或平台令牌。
- 资源路径必须为相对路径，且范围限定在目标 Skill 目录内。
- 除非用户明确要求更新 Skill，否则保留 Markdown 正文原意和措辞。
- 存在脚本代码块时只重建文件；除校验需要外，不得在转换过程中运行脚本。
- 校验失败时只修复结构性转换错误。未经用户批准不得改写领域内容。
