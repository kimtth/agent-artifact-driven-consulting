"""ADR pipeline workflow factory.

Wires the full pipeline into a single Workflow object:
  DocIngestAgent → ADRExtractionAgent → StubParserNode → BestPracticeAgent → ReportWriterNode
"""
import os

from agent_framework import WorkflowBuilder
from agent_framework.azure import AzureOpenAIResponsesClient
from azure.identity import AzureCliCredential

from agents.doc_ingest import create_doc_ingest_agent
from agents.adr_extraction import create_adr_extraction_agent
from agents.best_practice import create_best_practice_agent
from workflow.nodes import ReportWriterNode, StubParserNode


def _make_client() -> AzureOpenAIResponsesClient:
    return AzureOpenAIResponsesClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        deployment_name=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),  # sync credential — workflow manages lifecycle
    )


def create_pipeline(source_url: str, output_path: str):
    """Return a ready-to-run Workflow for the given source URL and output path."""
    client = _make_client()

    doc_ingest = create_doc_ingest_agent(client)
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
