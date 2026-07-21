---
name: md-skill-converter
description: Use when converting a knowledge-base-friendly pure Markdown skill document into a standard callable Codex skill folder, including reconstructing SKILL.md frontmatter, references, scripts, agents/openai.yaml metadata, validation, and safe handling of code blocks copied from Markdown.
---

# MD Skill Converter

Convert a pure Markdown skill file into a standard callable Codex skill. Do not treat the pure Markdown file as already installed.

## Inputs

Require one pure MD skill file that follows this shape:

- `# Pure MD Skill: <name>`
- `## Knowledge Base Metadata`
- `## Standard Skill Body`
- `## Standard Skill Metadata For Conversion`
- `## Resource Files For Conversion`
- zero or more resource sections named `### File: <relative-path>`

If any required section is missing, stop and ask for the source document or missing metadata.

## Conversion Steps

1. Extract `name` and `description` from `Standard Skill Metadata For Conversion`.
2. Validate the name: lowercase letters, numbers, and hyphens only.
3. Choose output directory. Default to `C:\Users\Administrator\.codex\skills\<name>` unless the user specifies another Codex skills directory.
4. Create `SKILL.md` with exactly this structure:

```markdown
---
name: <name>
description: <description>
---

<Standard Skill Body>
```

5. For each `### File: <relative-path>` block, recreate the file at that relative path under the skill folder.
6. Do not create files outside the target skill folder. Reject absolute paths, `..`, drive prefixes, and home-relative paths in resource file names.
7. If the pure MD includes `agents/openai.yaml`, recreate it. If absent, either generate minimal UI metadata or omit it when the runtime accepts omission.
8. If the pure MD includes scripts, preserve code exactly from the fenced block. Do not execute scripts during conversion unless validation requires it and the user has allowed execution.
9. Run the standard validator:

```powershell
$env:PYTHONUTF8='1'
$env:PYTHONPATH='C:\Users\Administrator\Documents\Codex\2026-07-14\zai\work\skill-validator-deps'
python C:\Users\Administrator\.codex\skills\.system\skill-creator\scripts\quick_validate.py C:\Users\Administrator\.codex\skills\<name>
```

10. Report converted path, validation result, and any omitted or blocked resource.

## Safety Rules

- Never infer missing secrets, API keys, signing passwords, merchant credentials, or platform tokens.
- Keep resource paths relative and scoped to the target skill folder.
- Preserve Markdown body wording unless the user explicitly asks to update the skill.
- If a script block is present, recreate it as a file only; do not run it as part of conversion unless needed for validation.
- If validator fails, fix only structural conversion errors. Do not rewrite domain content without user approval.
