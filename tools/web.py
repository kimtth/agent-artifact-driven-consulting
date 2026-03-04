"""Web tools — HTTP operations exposed to agents."""
import logging
from typing import Annotated

import httpx
from pydantic import Field
from agent_framework import tool

log = logging.getLogger(__name__)


@tool(approval_mode="never_require")
def fetch_url(
    url: Annotated[str, Field(description="URL of the documentation page to fetch")],
) -> str:
    """Fetch the text content of a web page (truncated to 60 000 chars)."""
    log.info("[2/5] DocIngestAgent — fetching %s ...", url)
    headers = {"User-Agent": "ADR-Agent/1.0"}
    with httpx.Client(follow_redirects=True, timeout=30) as client:
        response = client.get(url, headers=headers)
        response.raise_for_status()
        text = response.text[:60_000]
        log.info("[2/5] DocIngestAgent — fetched %d chars; handing off to ADRExtractionAgent...", len(text))
        return text
