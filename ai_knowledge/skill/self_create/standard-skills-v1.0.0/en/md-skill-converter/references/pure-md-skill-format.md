# Pure MD Skill Format

Use this format for knowledge bases that only accept `.md` files.

Required sections:

- `# Pure MD Skill: <name>`
- `## Knowledge Base Metadata`
- `## Standard Skill Body`
- `## Standard Skill Metadata For Conversion`
- `## Resource Files For Conversion`

Resource file section:

````markdown
### File: `references/example.md`

```markdown
file content
```
````

Conversion target:

```text
<skills-dir>/<name>/
  SKILL.md
  agents/openai.yaml
  references/...
  scripts/...
```

Reject unsafe resource paths:

- absolute paths
- paths containing `..`
- drive-prefixed paths
- paths beginning with `~`
