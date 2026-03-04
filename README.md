# ADR-Driven Consulting with GitHub Copilot

> Turn any documentation URL into structured Architecture Decision Records using GitHub Copilot agent mode **or** a reproducible multi-agent Python pipeline.

## 1. GitHub Copilot (GHCP)

GitHub Copilot is an AI pair-programmer embedded in VS Code. In this project it is used in **agent mode** — Copilot reads `.github/skills/` instruction files to gain domain knowledge and orchestrates multi-step tasks autonomously: fetching documentation, extracting architecture decisions, and writing ADRs, all within the editor.

Key files that shape Copilot's behaviour:

| File | Purpose |
|------|---------|
| `.github/skills/adr-normalization/SKILL.md` | Canonical ADR format & validation rules |
| `AGENTS.md` | Agent roster and pipeline overview |

sample output: `ADR_GHCP.md`

## 2. Reproducible Agent Framework Approach

The pipeline is implemented with the **Microsoft Agent Framework** (`agent-framework`) and runs end-to-end from a single URL to a finished `ADR.md`.

```
DocIngestAgent → ADRExtractionAgent → StubParserNode
              → BestPracticeAgent  → ReportWriterNode
```

Each stage has a single responsibility:

| Stage | Class / Factory | Output |
|-------|----------------|--------|
| Fetch docs | `create_doc_ingest_agent` | raw page text |
| Extract stubs | `create_adr_extraction_agent` | `ADRStubList` (JSON) |
| Parse & relay | `StubParserNode` | formatted prompt |
| Expand entries | `create_best_practice_agent` | `ADREntryList` (JSON) |
| Write report | `ReportWriterNode` | `ADR.md` |

sample output: `ADR_AGF.md`

### Quick start

```bash
cp .env.example .env          # set AZURE_AI_PROJECT_ENDPOINT and AZURE_AI_MODEL_DEPLOYMENT_NAME
az login
uv sync
uv run python main.py https://learn.microsoft.com/en-us/power-platform/alm/pipelines ADR.md
```
