"""ADR pipeline workflow factory.

Wires the full pipeline into a single Workflow object:
  DocIngestAgent → ADRExtractionAgent → StubParserNode → BestPracticeAgent → ReportWriterNode

Additional pipelines (2-step: DocIngestAgent → ExtractionAgent → WriterNode):
  prd   — DocIngestAgent → PRDExtractionAgent → PRDWriterNode
  tdd   — DocIngestAgent → TDDExtractionAgent → TDDWriterNode
  tasks — DocIngestAgent → TaskExtractionAgent → TaskWriterNode
"""
import os
from typing import Any, Literal

from agent_framework import WorkflowBuilder
from agent_framework.azure import AzureOpenAIResponsesClient
from azure.identity import AzureCliCredential

from agents.doc_ingest import create_doc_ingest_agent
from agents.adr_extraction import create_adr_extraction_agent
from agents.best_practice import create_best_practice_agent
from agents.prd_extraction import create_prd_extraction_agent
from agents.tdd_extraction import create_tdd_extraction_agent
from agents.task_extraction import create_task_extraction_agent
from workflow.nodes import (
    ReportWriterNode,
    StubParserNode,
    PRDWriterNode,
    TDDWriterNode,
    TaskWriterNode,
)

DocType = Literal["adr", "prd", "tdd", "tasks"]


def _make_client() -> AzureOpenAIResponsesClient:
    return AzureOpenAIResponsesClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        deployment_name=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),  # sync credential — workflow manages lifecycle
    )


def create_pipeline(source_url: str, output_path: str, doc_type: DocType = "adr") -> Any:
    """Return a ready-to-run Workflow for the given source URL, output path, and document type."""
    client = _make_client()
    doc_ingest = create_doc_ingest_agent(client)

    if doc_type == "prd":
        prd_extraction = create_prd_extraction_agent(client)
        prd_writer = PRDWriterNode(source_url, output_path)
        return (
            WorkflowBuilder(start_executor=doc_ingest)
            .add_edge(doc_ingest, prd_extraction)
            .add_edge(prd_extraction, prd_writer)
            .build()
        )

    if doc_type == "tdd":
        tdd_extraction = create_tdd_extraction_agent(client)
        tdd_writer = TDDWriterNode(source_url, output_path)
        return (
            WorkflowBuilder(start_executor=doc_ingest)
            .add_edge(doc_ingest, tdd_extraction)
            .add_edge(tdd_extraction, tdd_writer)
            .build()
        )

    if doc_type == "tasks":
        task_extraction = create_task_extraction_agent(client)
        task_writer = TaskWriterNode(source_url, output_path)
        return (
            WorkflowBuilder(start_executor=doc_ingest)
            .add_edge(doc_ingest, task_extraction)
            .add_edge(task_extraction, task_writer)
            .build()
        )

    # default: adr
    adr_extraction = create_adr_extraction_agent(client)
    stub_parser = StubParserNode(source_url)
    best_practice = create_best_practice_agent(client)
    report_writer = ReportWriterNode(source_url, output_path)

    return (
        WorkflowBuilder(start_executor=doc_ingest)
        .add_edge(doc_ingest, adr_extraction)
        .add_edge(adr_extraction, stub_parser)
        .add_edge(stub_parser, best_practice)
        .add_edge(best_practice, report_writer)
        .build()
    )
