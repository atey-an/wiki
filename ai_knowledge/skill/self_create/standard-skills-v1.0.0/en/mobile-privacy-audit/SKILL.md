---
name: mobile-privacy-audit
description: Use when auditing mobile app privacy consistency for uni-app, Android, iOS, or HarmonyOS projects, especially permission declarations, sensitive APIs, third-party SDKs, privacy policy text, store privacy forms, SDK consent timing, APK/AAB/IPA/HAP evidence, and review rejections about privacy or permissions.
---

# Mobile Privacy Audit

Audit consistency between actual behavior, declared permissions, packaged artifacts, third-party SDKs, and privacy disclosures. Static analysis is evidence collection, not legal approval.

## Start

1. Identify project root, target platforms, target stores, artifact paths, policy URL/files, SDK list, and consent flow.
2. Run the read-only auditor when files are available:

```powershell
python C:\Users\Administrator\.codex\skills\mobile-privacy-audit\scripts\audit_privacy.py <project-root> --format markdown
```

Add `--artifact <path>` for APK, AAB, IPA, HAP, or App Pack files.

3. Load references only as needed:

| Need | Reference |
| --- | --- |
| Finding states and evidence layers | `references/evidence-model.md` |
| APK/AAB/IPA/HAP extraction | `references/platform-evidence.md` |
| Third-party SDK consent timing | `references/sdk-consent.md` |
| Report format and severity | `references/report-schema.md` |

## Evidence Layers

Check four layers before drawing a conclusion:

- Source behavior: sensitive APIs, native bridge calls, SDK initialization, startup code.
- Declared configuration: `manifest.json`, Android manifest permissions, iOS usage descriptions, HarmonyOS permission JSON, store privacy forms when supplied.
- Packaged artifacts: final APK/AAB/IPA/HAP contents, because plugins and native builds can inject permissions after source review.
- Disclosures: privacy policy text, in-app permission purpose copy, store privacy questionnaire answers.

## Finding States

- `aligned`: behavior, declaration, artifact, and disclosure agree for the specific data type.
- `used-undisclosed`: code or SDK evidence indicates collection/use, but policy/store disclosure is absent or too vague.
- `used-undeclared`: code or artifact evidence indicates use, but the required platform permission or usage description is missing.
- `declared-unused`: permission, usage description, or disclosure exists, but no matching behavior was found in current static evidence.
- `manual-review`: static evidence is inconclusive, tooling is unavailable, SDK is obfuscated/dynamic, or runtime/server-side behavior must be verified.

## Guardrails

- Do not claim legal compliance, regulatory approval, or guaranteed store approval from static analysis.
- Treat obfuscated SDKs, remote configuration, hot updates, server-side processing, webviews, and dynamically loaded code as `manual-review` unless runtime evidence is supplied.
- Redact secrets, tokens, reviewer credentials, and private policy drafts.
- For each mismatch, cite file path, line number or artifact member, data type, expected disclosure/declaration, and exact verification step.
- Do not fix by wording alone when the actual behavior or permission should be removed, delayed until consent, or changed.

## Output

Use these headings in order:

1. `结论`: privacy readiness and highest-risk finding per platform.
2. `证据`: source/config/artifact/policy evidence with timestamps or paths.
3. `影响`: affected store checks, permissions, SDKs, data subjects, and release gates.
4. `整改`: code/config/policy/store-form changes in dependency order.
5. `验证`: repeatable static, package, and dynamic checks.
6. `未知项`: unresolved runtime, legal, SDK, or console facts.
