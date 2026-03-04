# AGENTS.md — ADR-Driven Consulting

This file defines the multi-agent pipeline that ingests documentation and produces Architecture Decision Records (ADRs).

## Pipeline Overview

```
User prompt (URL)
  └─► DocIngestAgent
        └─► ADRExtractionAgent
              └─► BestPracticeAgent  [uses: adr-normalization skill]
                    └─► ReportingAgent  ──► ADR.md
```

All agents are internal (`user-invocable: false`) and are orchestrated by the default GitHub Copilot agent.

---

## Agents

| Agent | File | Role |
|-------|------|------|
| DocIngestAgent | `.github/agents/doc-ingest.agent.md` | Fetch & normalize documentation pages |
| ADRExtractionAgent | `.github/agents/adr-extraction.agent.md` | Identify architectural decision points |
| BestPracticeAgent | `.github/agents/best-practice.agent.md` | Emit best-practice sections per ADR |
| ReportingAgent | `.github/agents/reporting.agent.md` | Compile and write the final ADR file |

---

## Skills

| Skill | File | Purpose |
|-------|------|---------|
| adr-normalization | `.github/skills/adr-normalization/SKILL.md` | Validate ADR fields and enforce `ADR-[A-Z]+-[0-9]{3}` format |

---

## ADR Canonical Format

```markdown
### ADR-PPL-NNN — Decision Area
**Context:** 1–2 sentences.
**Decision:** One imperative sentence.
**Status:** Proposed | Accepted | Deprecated
**Best Practices:**
- ...
**Source:** https://learn.microsoft.com/...
```

Required fields: `ID`, `Decision Area`, `Context`, `Decision`, `Status`, `Best Practices`, `Source`.

---

## Usage

Ask the copilot agent with a documentation URL:

```
generate ADR, store it in ADR.md
https://learn.microsoft.com/en-us/power-platform/alm/pipelines
```

---

## References

### ADR Methodology
- [ADR GitHub Organization](https://adr.github.io/) — canonical home for ADR tooling and templates
- [MADR (Markdown Architectural Decision Records)](https://github.com/adr/madr) — lightweight Markdown ADR template used as the basis for this format
- [ADR process by Michael Nygard](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) — original ADR concept article

