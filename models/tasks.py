"""Pydantic models for Task Lists."""
from pydantic import BaseModel, ConfigDict


class TaskItem(BaseModel):
    """A single implementation task derived from a TDD."""
    model_config = ConfigDict(extra="forbid")

    id: str                        # e.g. TASK-001
    title: str                     # Short imperative description
    overview: str                  # Purpose of this task
    deliverable: str               # Expected output
    dependencies: list[str]        # Task IDs or artifacts this task requires
    acceptance_criteria: list[str] # How to verify completion
    references: list[str]          # Specific PRD/TDD sections addressed
    out_of_scope: list[str]        # Explicitly excluded work
    tips: list[str]                # Libraries, patterns, resources helpful for implementation
    effort: str                    # small | medium | large


class TaskList(BaseModel):
    model_config = ConfigDict(extra="forbid")

    tasks: list[TaskItem]
