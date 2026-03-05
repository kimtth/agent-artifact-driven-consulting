"""Public API for the prompts package."""
from prompts.adr import ADR_EXTRACTION, BEST_PRACTICE, DOC_INGEST, REPORTING
from prompts.documents import PRD_EXTRACTION, TDD_EXTRACTION, TASK_EXTRACTION

__all__ = [
    "DOC_INGEST",
    "ADR_EXTRACTION",
    "BEST_PRACTICE",
    "REPORTING",
    "PRD_EXTRACTION",
    "TDD_EXTRACTION",
    "TASK_EXTRACTION",
]
