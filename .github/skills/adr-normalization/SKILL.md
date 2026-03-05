---
name: adr-normalization
description: "Normalize ADR entries to canonical format. Use when: validating ADR structure, checking required fields (ID, Decision Area, Context, Decision, Status, Best Practices, Source), fixing missing or malformed ADR sections."
---

# ADR Normalization Skill

Validates and normalizes ADR entries to the canonical format required by ReportingAgent.

## Required Fields

| Field | Required | Format |
|-------|----------|--------|
| ID | Yes | `ADR-PPL-NNN` |
| Decision Area | Yes | Title case string |
| Context | Yes | 1–2 sentences |
| Decision | Yes | 1 sentence, imperative |
| Status | Yes | `Proposed` \| `Accepted` \| `Deprecated` |
| Best Practices | Yes | Minimum 2 bullet points |
| Source | Yes | Valid URL |

## Normalization Rules

1. ID must match pattern `ADR-[A-Z]+-[0-9]{3}`
2. Status must be one of the three allowed values
3. Best Practices must be a bullet list (`-` prefix)
4. Source must be a resolvable Microsoft Learn URL

## Canonical Template

```markdown
### ADR-PPL-NNN — Decision Area
**Context:** ...
**Decision:** ...
**Status:** Proposed | Accepted | Deprecated
**Best Practices:**
- ...
- ...
**Source:** https://learn.microsoft.com/...
```

Write the file as `pipeline-adr.md` in the workspace root.