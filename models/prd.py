"""Pydantic models for Product Requirements Documents (PRDs)."""
from pydantic import BaseModel, ConfigDict


class PRDEntry(BaseModel):
    """A single PRD extracted from a document."""
    model_config = ConfigDict(extra="forbid")

    title: str                           # Short feature/product name
    background: str                      # Problem statement or use-case context
    goals: list[str]                     # What the requirements address
    target_audience: list[str]           # Intended user personas
    functional_requirements: list[str]   # What the changes do
    user_stories: list[str]              # "As a <persona>, I want <action>"
    constraints: list[str]               # Factors that limit the solution space
    success_metrics: list[str]           # Measurable indicators of success
    source_url: str


class PRDEntryList(BaseModel):
    model_config = ConfigDict(extra="forbid")

    entries: list[PRDEntry]
