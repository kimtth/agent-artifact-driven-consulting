"""Pydantic models for Technical Design Documents (TDDs)."""
from pydantic import BaseModel, ConfigDict


class TDDEntry(BaseModel):
    """A single TDD extracted from a document."""
    model_config = ConfigDict(extra="forbid")

    title: str
    overview: str                          # What the design covers
    goals: list[str]                       # Technical goals (not business goals)
    background: str                        # Existing infrastructure, patterns, context
    functional_requirements: list[str]     # What the system should do
    non_functional_requirements: list[str] # Security, scalability, performance, reliability
    high_level_design: str                 # Technical resources and relationships
    data_design: str                       # Data sources, schemas, entity relationships
    api_design: list[str]                  # Interaction points (endpoints, contracts)
    tech_stack: list[str]                  # Languages, frameworks, tools, infra
    security_considerations: list[str]     # Security best-practice guidelines
    scalability_performance: list[str]     # Load handling, bottlenecks, mitigations
    testing_strategy: list[str]            # Unit, integration, e2e test coverage
    deployment_plan: str                   # How the system is delivered to users
    monitoring_observability: list[str]    # Signals that confirm correct operation
    out_of_scope: list[str]                # Explicitly excluded items
    alternatives_considered: list[str]     # Other approaches and reasons for rejection
    source_url: str


class TDDEntryList(BaseModel):
    model_config = ConfigDict(extra="forbid")

    entries: list[TDDEntry]
