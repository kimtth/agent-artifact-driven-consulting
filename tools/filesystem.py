"""Filesystem tools — file I/O and report formatting exposed to agents."""
from datetime import date
from pathlib import Path
from typing import Annotated

from pydantic import Field
from agent_framework import tool

from models import ADREntryList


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
