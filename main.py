"""
ADR-Driven Consulting — reproducible multi-agent pipeline.

Workflow (agent_framework.WorkflowBuilder):
  DocIngestAgent → ADRExtractionAgent → StubParserNode
                 → BestPracticeAgent  → ReportWriterNode

Usage:
  uv run python main.py <url> [output_path]

Example:
  uv run python main.py https://learn.microsoft.com/en-us/power-platform/alm/pipelines ADR.md
"""
import asyncio
import logging
import sys

from dotenv import load_dotenv

from workflow.pipeline import create_pipeline

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(name)s  %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("adr_pipeline")

_DEFAULT_URL = "https://learn.microsoft.com/en-us/power-platform/alm/pipelines"
_DEFAULT_OUTPUT = "ADR.md"


async def run_pipeline(url: str, output: str) -> None:
    log.info("[1/5] Building pipeline  url=%s  output=%s", url, output)
    pipeline = create_pipeline(url, output)

    log.info("[2/5] Starting workflow — DocIngestAgent fetching URL...")
    events = await pipeline.run(f"Fetch and normalize documentation at: {url}")

    outputs = events.get_outputs()
    path = outputs[0] if outputs else output
    log.info("[5/5] Done — ADRs written to %s  (final state: %s)", path, events.get_final_state())


if __name__ == "__main__":
    target_url = sys.argv[1] if len(sys.argv) > 1 else _DEFAULT_URL
    target_file = sys.argv[2] if len(sys.argv) > 2 else _DEFAULT_OUTPUT
    asyncio.run(run_pipeline(target_url, target_file))
