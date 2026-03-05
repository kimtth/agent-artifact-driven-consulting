---
name: task-normalization
description: "Normalize task list entries to canonical format. Use when: validating task structure, checking required fields (id, title, overview, deliverable, dependencies, acceptance_criteria, references, out_of_scope, tips, effort), fixing missing or malformed task sections, verifying sequencing and dependency consistency."
---

# Task Normalization Skill

Validates and normalizes task list entries to the canonical format required by TaskWriterNode.

## Required Fields

| Field | Required | Format |
|-------|----------|--------|
| id | Yes | `TASK-NNN` (three-digit, zero-padded) |
| title | Yes | Short imperative string |
| overview | Yes | 2–3 sentences explaining purpose and context |
| deliverable | Yes | Single sentence describing verifiable output |
| dependencies | No | List of `TASK-NNN` IDs (may be empty) |
| acceptance_criteria | Yes | List, minimum 2 verifiable conditions |
| references | No | List of PRD/TDD section references (may be empty) |
| out_of_scope | No | List (may be empty) |
| tips | No | List (may be empty) |
| effort | Yes | One of `small` \| `medium` \| `large` |

## Normalization Rules

1. `id` must match pattern `TASK-[0-9]{3}` and be sequentially ordered
2. `dependencies` must only reference `TASK-NNN` IDs that appear earlier in the same list
3. `acceptance_criteria` must be testable/verifiable (start with a verb or measurable condition)
4. `effort` must be exactly one of the three allowed values
5. `title` should begin with an imperative verb (e.g., "Implement", "Add", "Create", "Configure")
6. No circular dependencies are allowed

## Canonical Template

```markdown
### TASK-NNN — <title>

**Overview:** <overview>

**Deliverable:** <deliverable>
**Effort:** small | medium | large

**Dependencies:**
- TASK-NNN

**Acceptance Criteria:**
- <verifiable condition>
- <verifiable condition>

**References:**
- <PRD/TDD section>

**Out of Scope:**
- <item>

**Tips:**
- <library, pattern, or resource>
```

Write the file as `pipeline-tasks.md` in the workspace root.