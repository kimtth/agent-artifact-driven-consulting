"""
ADR-Driven Consulting — reproducible multi-agent pipeline.

Workflow (agent_framework.WorkflowBuilder):
  adr   (default): DocIngestAgent → ADRExtractionAgent → StubParserNode → BestPracticeAgent → ReportWriterNode
  prd:             DocIngestAgent → PRDExtractionAgent → PRDWriterNode
  tdd:             DocIngestAgent → TDDExtractionAgent → TDDWriterNode
  tasks:           DocIngestAgent → TaskExtractionAgent → TaskWriterNode

Usage:
  uv run python main.py <url> [output_path] [--type adr|prd|tdd|tasks]

Examples:
  uv run python main.py https://learn.microsoft.com/en-us/power-platform/alm/pipelines ADR.md
  uv run python main.py https://example.com/spec PRD.md --type prd
  uv run python main.py https://example.com/design TDD.md --type tdd
  uv run python main.py https://example.com/design TASKS.md --type tasks
"""
import argparse
import asyncio
import logging

from dotenv import load_dotenv

from workflow.pipeline import create_pipeline, DocType

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(name)s  %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("adr_pipeline")

_DEFAULT_URL: str = "https://learn.microsoft.com/en-us/power-platform/alm/pipelines"
_DEFAULT_OUTPUT_BY_TYPE: dict[str, str] = {
    "adr": "ADR.md",
    "prd": "PRD.md",
    "tdd": "TDD.md",
    "tasks": "TASKS.md",
}


async def run_pipeline(url: str, output: str, doc_type: DocType) -> None:
    log.info("[1] Building pipeline  type=%s  url=%s  output=%s", doc_type, url, output)
    pipeline = create_pipeline(url, output, doc_type)

    log.info("[2] Starting workflow — DocIngestAgent fetching URL...")
    events = await pipeline.run(f"Fetch and normalize documentation at: {url}")

    outputs: list[str] = events.get_outputs()
    path: str = outputs[0] if outputs else output
    log.info("Done — document written to %s  (final state: %s)", path, events.get_final_state())


def _parse_args(args: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments. Pass *args* explicitly to enable unit-testing."""
    parser = argparse.ArgumentParser(
        description="Extract structured artifacts from documentation URLs."
    )
    parser.add_argument("url", nargs="?", default=_DEFAULT_URL, help="URL to fetch")
    parser.add_argument("output", nargs="?", default=None, help="Output file path")
    parser.add_argument(
        "--type",
        dest="doc_type",
        choices=["adr", "prd", "tdd", "tasks"],
        default="adr",
        help="Type of document to extract (default: adr)",
    )
    return parser.parse_args(args)


if __name__ == "__main__":
    _args = _parse_args()
    _doc_type: DocType = _args.doc_type
    _output: str = _args.output or _DEFAULT_OUTPUT_BY_TYPE[_doc_type]
    asyncio.run(run_pipeline(_args.url, _output, _doc_type))
