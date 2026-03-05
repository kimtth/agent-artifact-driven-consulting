# AGENTS.md — ADR-Driven Consulting

This file defines the multi-agent pipelines that ingest documentation and produce structured software artifacts: Architecture Decision Records (ADRs), Product Requirements Documents (PRDs), Technical Design Documents (TDDs), and Task Lists.

## Pipeline Overview

```
User prompt (URL + --type flag)
  └─► DocIngestAgent
        ├─► [--type adr]   ADRExtractionAgent → BestPracticeAgent  [uses: adr-normalization]  ──► ADR.md
        ├─► [--type prd]   PRDExtractionAgent [uses: prd-normalization]  ──► PRD.md
        ├─► [--type tdd]   TDDExtractionAgent [uses: tdd-normalization]  ──► TDD.md
        └─► [--type tasks] TaskExtractionAgent [uses: task-normalization] ──► TASKS.md
```

All agents are internal (`user-invocable: false`) and are orchestrated by the default GitHub Copilot agent.

---

## Agents

| Agent | File | Role | Output |
|-------|------|------|--------|
| DocIngestAgent | `.github/agents/doc-ingest.agent.md` | Fetch & normalize documentation pages | Structured markdown |
| ADRExtractionAgent | `.github/agents/adr-extraction.agent.md` | Identify architectural decision points | `ADRStubList` (JSON) |
| BestPracticeAgent | `.github/agents/best-practice.agent.md` | Emit best-practice sections per ADR | `ADREntryList` (JSON) |
| ReportingAgent | `.github/agents/reporting.agent.md` | Compile and write the final ADR file | `ADR.md` |
| PRDExtractionAgent | `.github/agents/prd-extraction.agent.md` | Extract PRD fields from documentation | `PRDEntryList` (JSON) |
| TDDExtractionAgent | `.github/agents/tdd-extraction.agent.md` | Extract TDD fields from documentation | `TDDEntryList` (JSON) |
| TaskExtractionAgent | `.github/agents/task-extraction.agent.md` | Convert TDD into ordered task list | `TaskList` (JSON) |

---

## Skills

| Skill | File | Purpose |
|-------|------|---------|
| adr-normalization | `.github/skills/adr-normalization/SKILL.md` | Validate ADR fields and enforce `ADR-[A-Z]+-[0-9]{3}` format |
| prd-normalization | `.github/skills/prd-normalization/SKILL.md` | Validate PRD fields (title, goals, user stories, success metrics) |
| tdd-normalization | `.github/skills/tdd-normalization/SKILL.md` | Validate TDD fields (design, stack, security, testing strategy) |
| task-normalization | `.github/skills/task-normalization/SKILL.md` | Validate task fields and enforce `TASK-NNN` sequencing rules |

---

## Canonical Formats

### ADR

```markdown
### ADR-PPL-NNN — Decision Area
**Context:** 1–2 sentences.
**Decision:** One imperative sentence.
**Status:** Proposed | Accepted | Deprecated
**Best Practices:**
- ...
**Source:** https://...
```

Required fields: `ID`, `Decision Area`, `Context`, `Decision`, `Status`, `Best Practices`, `Source`.

### PRD

```markdown
## Feature Title

**Background:** Problem statement or use-case context.
**Goals:** - ...
**Target Audience:** - ...
**Functional Requirements:** - ...
**User Stories:** - As a <persona>, I want <action>
**Constraints:** - ...
**Success Metrics:** - ...
**Source:** https://...
```

### TDD

```markdown
## Design Title

**Overview:** ...  **Background:** ...
**Technical Goals:** - ...
**Functional Requirements:** - ...  **Non-Functional Requirements:** - ...
**High-Level Design:** ...  **Data Design:** ...
**API Design:** - ...  **Technology Stack:** - ...
**Security Considerations:** - ...  **Scalability / Performance:** - ...
**Testing Strategy:** - ...  **Deployment Plan:** ...
**Monitoring / Observability:** - ...
**Out of Scope:** - ...  **Alternatives Considered:** - ...
**Source:** https://...
```

### Task

```markdown
### TASK-NNN — Short Imperative Title
**Overview:** ...
**Deliverable:** ...  **Effort:** small | medium | large
**Dependencies:** - TASK-NNN
**Acceptance Criteria:** - ...
**References:** - TDD §...
**Out of Scope:** - ...  **Tips:** - ...
```

---

## Usage

### GitHub Copilot Agent Mode

```
generate ADR, store it in ADR.md
https://learn.microsoft.com/en-us/power-platform/alm/pipelines
```

```
generate PRD from https://example.com/spec, store it in PRD.md
```

### Python Pipeline (CLI)

```bash
uv run python main.py <url> [output_path] [--type adr|prd|tdd|tasks]
```

---

## References

### ADR Methodology
- [ADR GitHub Organization](https://adr.github.io/) — canonical home for ADR tooling and templates
- [MADR (Markdown Architectural Decision Records)](https://github.com/adr/madr) — lightweight Markdown ADR template used as the basis for this format
- [ADR process by Michael Nygard](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) — original ADR concept article

### Artifact Methodology
- [The importance of artifacts in AI-assisted programming](https://humanwhocodes.com/blog/2026/02/artifacts-ai-assisted-programming/) — PRDs, ADRs, TDDs, and task lists as the traceability backbone for AI-assisted development

