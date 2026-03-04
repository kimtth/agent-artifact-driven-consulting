"""Pydantic models for the ADR pipeline."""
from pydantic import BaseModel, ConfigDict


class ADRStub(BaseModel):
    """Lightweight ADR record emitted by ADRExtractionAgent."""
    model_config = ConfigDict(extra="forbid")

    id: str             # e.g. ADR-PPL-001
    decision_area: str  # Title Case
    description: str    # one-line summary
    source_url: str


class ADRStubList(BaseModel):
    model_config = ConfigDict(extra="forbid")

    stubs: list[ADRStub]


class ADREntry(BaseModel):
    """Fully expanded ADR record emitted by BestPracticeAgent."""
    model_config = ConfigDict(extra="forbid")

    id: str
    decision_area: str
    context: str              # 1–2 sentences
    decision: str             # one imperative sentence
    status: str               # Proposed | Accepted | Deprecated
    best_practices: list[str] # minimum 4 bullets
    source_url: str


class ADREntryList(BaseModel):
    model_config = ConfigDict(extra="forbid")

    entries: list[ADREntry]
