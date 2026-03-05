---
name: prd-normalization
description: "Normalize PRD entries to canonical format. Use when: validating PRD structure, checking required fields (title, background, goals, target_audience, functional_requirements, user_stories, constraints, success_metrics, source_url), fixing missing or malformed PRD sections."
---

# PRD Normalization Skill

Validates and normalizes PRD entries to the canonical format required by PRDWriterNode.

## Required Fields

| Field | Required | Format |
|-------|----------|--------|
| title | Yes | Short feature/product name string |
| background | Yes | 2–3 sentences |
| goals | Yes | List, minimum 1 item |
| target_audience | Yes | List, minimum 1 persona |
| functional_requirements | Yes | List of imperative sentences, minimum 1 |
| user_stories | Yes | List in "As a <persona>, I want <action>" format, minimum 1 |
| constraints | No | List (may be empty) |
| success_metrics | Yes | List of measurable indicators, minimum 1 |
| source_url | Yes | Valid URL |

## Normalization Rules

1. `title` must be non-empty and in Title Case
2. `user_stories` must follow the pattern `As a ..., I want ...`
3. All list fields must use flat strings (no nested objects)
4. `source_url` must begin with `https://`
5. `success_metrics` must be measurable (contain a number or percentage where possible)

## Canonical Template

```markdown
## <title>

**Background:** <background>

**Goals:**
- <goal>

**Target Audience:**
- <persona>

**Functional Requirements:**
- <requirement>

**User Stories:**
- As a <persona>, I want <action>

**Constraints:**
- <constraint>

**Success Metrics:**
- <metric>

**Source:** https://...
```

Write the file as `pipeline-prd.md` in the workspace root.