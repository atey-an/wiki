# 纯 MD Skill 格式

只接受 `.md` 文件的知识库使用此格式。

必需章节：

- `# Pure MD Skill: <name>`
- `## Knowledge Base Metadata`
- `## Standard Skill Body`
- `## Standard Skill Metadata For Conversion`
- `## Resource Files For Conversion`

资源文件章节：

````markdown
### File: `references/example.md`

```markdown
文件内容
```
````

转换目标：

```text
<skills-dir>/<name>/
  SKILL.md
  agents/openai.yaml
  references/...
  scripts/...
```

拒绝不安全的资源路径：

- 绝对路径
- 包含 `..` 的路径
- 带盘符前缀的路径
- 以 `~` 开头的路径
