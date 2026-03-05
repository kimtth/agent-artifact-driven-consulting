"""Deterministic formatter unit tests — no LLM required."""
import pytest

from models import (
    ADREntry,
    ADREntryList,
    PRDEntry,
    PRDEntryList,
    TDDEntry,
    TDDEntryList,
    TaskItem,
    TaskList,
)
from tools.filesystem import (
    format_report,
    format_prd_report,
    format_tdd_report,
    format_task_report,
)


# ---------------------------------------------------------------------------
# ADR formatter
# ---------------------------------------------------------------------------

def test_format_adr_report_empty() -> None:
    report: str = format_report(ADREntryList(entries=[]), "https://example.com")
    assert "# Architecture Decision Records" in report
    assert "https://example.com" in report


def test_format_adr_report_with_entry() -> None:
    entry = ADREntry(
        id="ADR-001",
        decision_area="Test Area",
        context="Why this matters.",
        decision="Use testing.",
        status="Accepted",
        best_practices=["Practice one", "Practice two", "Practice three", "Practice four"],
        source_url="https://example.com",
    )
    report: str = format_report(ADREntryList(entries=[entry]), "https://example.com")
    assert "ADR-001" in report
    assert "Test Area" in report
    assert "Accepted" in report
    assert "Practice one" in report


# ---------------------------------------------------------------------------
# PRD formatter
# ---------------------------------------------------------------------------

def test_format_prd_report_empty() -> None:
    report: str = format_prd_report(PRDEntryList(entries=[]), "https://example.com")
    assert "# Product Requirements Documents" in report
    assert "https://example.com" in report


def test_format_prd_report_with_entry() -> None:
    entry = PRDEntry(
        title="Cart Feature",
        background="Users need to save items.",
        goals=["Increase conversion"],
        target_audience=["Shoppers"],
        functional_requirements=["Save items to cart"],
        user_stories=["As a shopper, I want to save items"],
        constraints=["Must work offline"],
        success_metrics=["10% conversion lift"],
        source_url="https://example.com",
    )
    report: str = format_prd_report(PRDEntryList(entries=[entry]), "https://example.com")
    assert "Cart Feature" in report
    assert "Increase conversion" in report
    assert "As a shopper" in report


# ---------------------------------------------------------------------------
# TDD formatter
# ---------------------------------------------------------------------------

def test_format_tdd_report_empty() -> None:
    report: str = format_tdd_report(TDDEntryList(entries=[]), "https://example.com")
    assert "# Technical Design Documents" in report
    assert "https://example.com" in report


def test_format_tdd_report_with_entry() -> None:
    entry = TDDEntry(
        title="Save-For-Later Service",
        overview="Design for the save-for-later backend.",
        goals=["Low-latency reads"],
        background="Existing PostgreSQL + Redis stack.",
        functional_requirements=["POST /saved_items stores item"],
        non_functional_requirements=["p99 < 100ms"],
        high_level_design="API → Redis cache → PostgreSQL store",
        data_design="saved_items table; Redis key saved:{user_id}",
        api_design=["POST /saved_items", "GET /saved_items"],
        tech_stack=["Python", "FastAPI", "Redis", "PostgreSQL"],
        security_considerations=["Auth required on all endpoints"],
        scalability_performance=["Redis TTL prevents unbounded growth"],
        testing_strategy=["Unit tests for cache logic", "Integration tests for endpoints"],
        deployment_plan="Deploy via GitHub Actions to Azure Container Apps.",
        monitoring_observability=["Prometheus metrics on cache hit/miss"],
        out_of_scope=["Bulk export"],
        alternatives_considered=["DynamoDB — rejected due to existing stack"],
        source_url="https://example.com",
    )
    report: str = format_tdd_report(TDDEntryList(entries=[entry]), "https://example.com")
    assert "Save-For-Later Service" in report
    assert "PostgreSQL" in report
    assert "POST /saved_items" in report


# ---------------------------------------------------------------------------
# Task formatter
# ---------------------------------------------------------------------------

def test_format_task_report_empty() -> None:
    report: str = format_task_report(TaskList(tasks=[]), "https://example.com")
    assert "# Task List" in report
    assert "https://example.com" in report


def test_format_task_report_with_entry() -> None:
    task = TaskItem(
        id="TASK-001",
        title="Implement POST /saved_items endpoint",
        overview="Create the endpoint that stores items for authenticated users.",
        deliverable="Working POST endpoint with tests.",
        dependencies=[],
        acceptance_criteria=["Returns 201 on success", "Writes to PostgreSQL"],
        references=["TDD §API Design"],
        out_of_scope=["Bulk insert"],
        tips=["Reuse existing auth middleware"],
        effort="medium",
    )
    report: str = format_task_report(TaskList(tasks=[task]), "https://example.com")
    assert "TASK-001" in report
    assert "medium" in report
    assert "Returns 201 on success" in report
