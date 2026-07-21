# Evidence Model

Use findings only at the data-type level: location, camera, microphone, contacts, device identifiers, SDK analytics, push, crash, ads, payment, or custom data.

## States

- `aligned`: source behavior, platform declaration, package evidence, and disclosure agree.
- `used-undisclosed`: behavior exists but policy/store form does not disclose it.
- `used-undeclared`: behavior exists but platform permission, usage description, or packaged declaration is absent.
- `declared-unused`: permission/disclosure exists without matching static behavior. Confirm plugin injection and runtime code before removal.
- `manual-review`: static evidence is insufficient, tooling is missing, SDK behavior is opaque, remote config/hot update/webview/server-side processing exists, or consent timing must be observed dynamically.

## Evidence Quality

Prefer final artifact evidence over source assumptions. Prefer line/file evidence over keyword summaries. Preserve unknowns instead of upgrading a finding to compliant.
