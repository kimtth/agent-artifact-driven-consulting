---
name: tdd-normalization
description: "Normalize TDD entries to canonical format. Use when: validating TDD structure, checking required fields (title, overview, goals, background, functional_requirements, non_functional_requirements, high_level_design, data_design, api_design, tech_stack, security_considerations, scalability_performance, testing_strategy, deployment_plan, monitoring_observability, out_of_scope, alternatives_considered, source_url), fixing missing or malformed TDD sections."
---

# TDD Normalization Skill

Validates and normalizes TDD entries to the canonical format required by TDDWriterNode.

## Required Fields

| Field | Required | Format |
|-------|----------|--------|
| title | Yes | Short design name string |
| overview | Yes | 1–2 sentences |
| goals | Yes | List, minimum 1 technical goal |
| background | Yes | Non-empty string |
| functional_requirements | Yes | List, minimum 1 item |
| non_functional_requirements | Yes | List, minimum 1 item (security/perf/reliability) |
| high_level_design | Yes | Non-empty string describing resource relationships |
| data_design | Yes | Non-empty string (schemas, tables, keys) |
| api_design | No | List (may be empty if no API surface) |
| tech_stack | Yes | List, minimum 1 item |
| security_considerations | Yes | List, minimum 1 item |
| scalability_performance | Yes | List, minimum 1 item |
| testing_strategy | Yes | List, minimum 1 item |
| deployment_plan | Yes | Non-empty string |
| monitoring_observability | Yes | List, minimum 1 item |
| out_of_scope | No | List (may be empty) |
| alternatives_considered | No | List (may be empty) |
| source_url | Yes | Valid URL |

## Normalization Rules

1. `title` must be non-empty
2. `non_functional_requirements` must address at least one of: security, performance, scalability, or reliability
3. `testing_strategy` must mention at least one of: unit, integration, e2e, or contract testing
4. `source_url` must begin with `https://`
5. `out_of_scope` items should be explicit statements of exclusion (start with a noun or verb)

## Canonical Template

```markdown
## <title>

**Overview:** <overview>

**Background:** <background>

**Technical Goals:**
- <goal>

**Functional Requirements:**
- <requirement>

**Non-Functional Requirements:**
- <requirement>

**High-Level Design:** <description>

**Data Design:** <description>

**API Design:**
- <endpoint or contract>

**Technology Stack:**
- <item>

**Security Considerations:**
- <guideline>

**Scalability / Performance:**
- <note>

**Testing Strategy:**
- <approach>

**Deployment Plan:** <description>

**Monitoring / Observability:**
- <signal>

**Out of Scope:**
- <item>

**Alternatives Considered:**
- <option — reason for rejection>

**Source:** https://...
```

Write the file as `pipeline-tdd.md` in the workspace root.