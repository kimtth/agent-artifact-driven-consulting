"""Filesystem tools — file I/O and report formatting exposed to agents."""
from datetime import date
from pathlib import Path
from typing import Annotated

from pydantic import Field
from agent_framework import tool

from models import ADREntryList, PRDEntryList, TDDEntryList, TaskList


@tool(approval_mode="never_require")
def write_file(
    path: Annotated[str, Field(description="File path to write")],
    content: Annotated[str, Field(description="Full file content to write verbatim")],
) -> str:
    """Write text content to a file, creating parent directories as needed."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return f"Wrote {len(content):,} characters to {p}"


def format_report(entries: ADREntryList, source_url: str) -> str:
    """Render ADR entries to canonical markdown — deterministic, no LLM variation."""
    today = date.today().strftime("%B %d, %Y")
    lines: list[str] = [
        "# Architecture Decision Records",
        "",
        f"> Source: [{source_url}]({source_url})  ",
        f"> Generated: {today}",
        "",
        "---",
        "",
        "## Summary Table",
        "",
        "| ID | Decision Area | Status |",
        "|----|---------------|--------|",
    ]
    for e in entries.entries:
        lines.append(f"| {e.id} | {e.decision_area} | {e.status} |")

    lines += ["", "---", ""]

    for e in entries.entries:
        lines += [
            f"### {e.id} — {e.decision_area}",
            f"**Context:** {e.context}  ",
            f"**Decision:** {e.decision}  ",
            f"**Status:** {e.status}  ",
            "**Best Practices:**",
        ]
        for bp in e.best_practices:
            lines.append(f"- {bp.lstrip('- ').strip()}")
        lines += [f"**Source:** {e.source_url}", "", "---", ""]

    return "\n".join(lines)


def format_prd_report(entries: PRDEntryList, source_url: str) -> str:
    """Render PRD entries to canonical markdown."""
    today = date.today().strftime("%B %d, %Y")
    lines: list[str] = [
        "# Product Requirements Documents",
        "",
        f"> Source: [{source_url}]({source_url})  ",
        f"> Generated: {today}",
        "",
        "---",
        "",
        "## Summary Table",
        "",
        "| # | Title | Goals | Personas |",
        "|---|-------|-------|----------|",
    ]
    for i, e in enumerate(entries.entries, 1):
        goals = "; ".join(e.goals[:2])
        personas = ", ".join(e.target_audience[:2])
        lines.append(f"| {i} | {e.title} | {goals} | {personas} |")

    lines += ["", "---", ""]

    for e in entries.entries:
        lines += [
            f"## {e.title}",
            "",
            f"**Background:** {e.background}",
            "",
            "**Goals:**",
        ]
        for g in e.goals:
            lines.append(f"- {g.lstrip('- ').strip()}")
        lines += ["", "**Target Audience:**"]
        for p in e.target_audience:
            lines.append(f"- {p.lstrip('- ').strip()}")
        lines += ["", "**Functional Requirements:**"]
        for r in e.functional_requirements:
            lines.append(f"- {r.lstrip('- ').strip()}")
        lines += ["", "**User Stories:**"]
        for s in e.user_stories:
            lines.append(f"- {s.lstrip('- ').strip()}")
        if e.constraints:
            lines += ["", "**Constraints:**"]
            for c in e.constraints:
                lines.append(f"- {c.lstrip('- ').strip()}")
        lines += ["", "**Success Metrics:**"]
        for m in e.success_metrics:
            lines.append(f"- {m.lstrip('- ').strip()}")
        lines += ["", f"**Source:** {e.source_url}", "", "---", ""]

    return "\n".join(lines)


def format_tdd_report(entries: TDDEntryList, source_url: str) -> str:
    """Render TDD entries to canonical markdown."""
    today = date.today().strftime("%B %d, %Y")
    lines: list[str] = [
        "# Technical Design Documents",
        "",
        f"> Source: [{source_url}]({source_url})  ",
        f"> Generated: {today}",
        "",
        "---",
        "",
    ]

    for e in entries.entries:
        lines += [
            f"## {e.title}",
            "",
            f"**Overview:** {e.overview}",
            "",
            f"**Background:** {e.background}",
            "",
            "**Technical Goals:**",
        ]
        for g in e.goals:
            lines.append(f"- {g.lstrip('- ').strip()}")
        lines += ["", "**Functional Requirements:**"]
        for r in e.functional_requirements:
            lines.append(f"- {r.lstrip('- ').strip()}")
        lines += ["", "**Non-Functional Requirements:**"]
        for r in e.non_functional_requirements:
            lines.append(f"- {r.lstrip('- ').strip()}")
        lines += ["", f"**High-Level Design:** {e.high_level_design}", ""]
        lines += [f"**Data Design:** {e.data_design}", ""]
        if e.api_design:
            lines += ["**API Design:**"]
            for a in e.api_design:
                lines.append(f"- {a.lstrip('- ').strip()}")
            lines.append("")
        lines += ["**Technology Stack:**"]
        for t in e.tech_stack:
            lines.append(f"- {t.lstrip('- ').strip()}")
        lines += ["", "**Security Considerations:**"]
        for s in e.security_considerations:
            lines.append(f"- {s.lstrip('- ').strip()}")
        lines += ["", "**Scalability / Performance:**"]
        for s in e.scalability_performance:
            lines.append(f"- {s.lstrip('- ').strip()}")
        lines += ["", "**Testing Strategy:**"]
        for t in e.testing_strategy:
            lines.append(f"- {t.lstrip('- ').strip()}")
        lines += ["", f"**Deployment Plan:** {e.deployment_plan}", ""]
        lines += ["**Monitoring / Observability:**"]
        for m in e.monitoring_observability:
            lines.append(f"- {m.lstrip('- ').strip()}")
        if e.out_of_scope:
            lines += ["", "**Out of Scope:**"]
            for o in e.out_of_scope:
                lines.append(f"- {o.lstrip('- ').strip()}")
        if e.alternatives_considered:
            lines += ["", "**Alternatives Considered:**"]
            for a in e.alternatives_considered:
                lines.append(f"- {a.lstrip('- ').strip()}")
        lines += ["", f"**Source:** {e.source_url}", "", "---", ""]

    return "\n".join(lines)


def format_task_report(task_list: TaskList, source_url: str) -> str:
    """Render a task list to canonical markdown."""
    today = date.today().strftime("%B %d, %Y")
    lines: list[str] = [
        "# Task List",
        "",
        f"> Source: [{source_url}]({source_url})  ",
        f"> Generated: {today}",
        "",
        "---",
        "",
        "## Summary Table",
        "",
        "| ID | Title | Effort | Dependencies |",
        "|----|-------|--------|--------------|",
    ]
    for t in task_list.tasks:
        deps = ", ".join(t.dependencies) if t.dependencies else "—"
        lines.append(f"| {t.id} | {t.title} | {t.effort} | {deps} |")

    lines += ["", "---", ""]

    for t in task_list.tasks:
        lines += [
            f"### {t.id} — {t.title}",
            "",
            f"**Overview:** {t.overview}",
            "",
            f"**Deliverable:** {t.deliverable}",
            f"**Effort:** {t.effort}",
            "",
        ]
        if t.dependencies:
            lines += ["**Dependencies:**"]
            for d in t.dependencies:
                lines.append(f"- {d.lstrip('- ').strip()}")
            lines.append("")
        lines += ["**Acceptance Criteria:**"]
        for c in t.acceptance_criteria:
            lines.append(f"- {c.lstrip('- ').strip()}")
        if t.references:
            lines += ["", "**References:**"]
            for r in t.references:
                lines.append(f"- {r.lstrip('- ').strip()}")
        if t.out_of_scope:
            lines += ["", "**Out of Scope:**"]
            for o in t.out_of_scope:
                lines.append(f"- {o.lstrip('- ').strip()}")
        if t.tips:
            lines += ["", "**Tips:**"]
            for tip in t.tips:
                lines.append(f"- {tip.lstrip('- ').strip()}")
        lines += ["", "---", ""]

    return "\n".join(lines)
