"""Custom Executor nodes that bridge agent outputs in the ADR workflow.

Both nodes are class-based Executors so they can capture (source_url, output_path)
in __init__ while staying compatible with the WorkflowBuilder API.
"""
import logging
from pathlib import Path
from typing import Never

from agent_framework import (
    AgentExecutorRequest,
    AgentExecutorResponse,
    Executor,
    Message,
    WorkflowContext,
    handler,
)

from models import ADREntryList, ADRStubList, PRDEntryList, TDDEntryList, TaskList
from tools.filesystem import format_report, format_prd_report, format_tdd_report, format_task_report

log = logging.getLogger(__name__)


class StubParserNode(Executor):
    """Parse the extraction agent's JSON ADRStubList and emit a prompt for BestPracticeAgent."""

    def __init__(self, source_url: str) -> None:
        super().__init__(id="stub_parser")
        self._source_url = source_url

    @handler
    async def parse(
        self,
        response: AgentExecutorResponse,
        ctx: WorkflowContext[AgentExecutorRequest],
    ) -> None:
        stubs = ADRStubList.model_validate_json(response.agent_response.text)
        log.info("[3/5] StubParserNode — parsed %d stubs; sending to BestPracticeAgent...", len(stubs.stubs))
        stub_lines = "\n".join(
            f"- {s.id} | {s.decision_area} | {s.description}" for s in stubs.stubs
        )
        # Carry forward the full conversation and inject a targeted best-practice prompt.
        conversation = list(response.full_conversation or response.agent_response.messages)
        conversation.append(
            Message("user", [f"Generate full ADR entries (source: {self._source_url}):\n{stub_lines}"])
        )
        await ctx.send_message(AgentExecutorRequest(messages=conversation))


class ReportWriterNode(Executor):
    """Parse the best-practice agent's JSON ADREntryList, write the report, yield the path."""

    def __init__(self, source_url: str, output_path: str) -> None:
        super().__init__(id="report_writer")
        self._source_url = source_url
        self._output_path = output_path

    @handler
    async def write(
        self,
        response: AgentExecutorResponse,
        ctx: WorkflowContext[Never, str],
    ) -> None:
        entries = ADREntryList.model_validate_json(response.agent_response.text)
        log.info("[4/5] ReportWriterNode — writing %d ADR entries to %s...", len(entries.entries), self._output_path)
        report = format_report(entries, self._source_url)
        Path(self._output_path).write_text(report, encoding="utf-8")
        await ctx.yield_output(self._output_path)


class PRDWriterNode(Executor):
    """Parse PRDExtractionAgent JSON, write PRD report, yield the path."""

    def __init__(self, source_url: str, output_path: str) -> None:
        super().__init__(id="prd_writer")
        self._source_url = source_url
        self._output_path = output_path

    @handler
    async def write(
        self,
        response: AgentExecutorResponse,
        ctx: WorkflowContext[Never, str],
    ) -> None:
        entries = PRDEntryList.model_validate_json(response.agent_response.text)
        log.info("[3/3] PRDWriterNode — writing %d PRD entries to %s...", len(entries.entries), self._output_path)
        report = format_prd_report(entries, self._source_url)
        Path(self._output_path).write_text(report, encoding="utf-8")
        await ctx.yield_output(self._output_path)


class TDDWriterNode(Executor):
    """Parse TDDExtractionAgent JSON, write TDD report, yield the path."""

    def __init__(self, source_url: str, output_path: str) -> None:
        super().__init__(id="tdd_writer")
        self._source_url = source_url
        self._output_path = output_path

    @handler
    async def write(
        self,
        response: AgentExecutorResponse,
        ctx: WorkflowContext[Never, str],
    ) -> None:
        entries = TDDEntryList.model_validate_json(response.agent_response.text)
        log.info("[3/3] TDDWriterNode — writing %d TDD entries to %s...", len(entries.entries), self._output_path)
        report = format_tdd_report(entries, self._source_url)
        Path(self._output_path).write_text(report, encoding="utf-8")
        await ctx.yield_output(self._output_path)


class TaskWriterNode(Executor):
    """Parse TaskExtractionAgent JSON, write task list report, yield the path."""

    def __init__(self, source_url: str, output_path: str) -> None:
        super().__init__(id="task_writer")
        self._source_url = source_url
        self._output_path = output_path

    @handler
    async def write(
        self,
        response: AgentExecutorResponse,
        ctx: WorkflowContext[Never, str],
    ) -> None:
        task_list = TaskList.model_validate_json(response.agent_response.text)
        log.info("[3/3] TaskWriterNode — writing %d tasks to %s...", len(task_list.tasks), self._output_path)
        report = format_task_report(task_list, self._source_url)
        Path(self._output_path).write_text(report, encoding="utf-8")
        await ctx.yield_output(self._output_path)
