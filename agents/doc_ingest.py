"""DocIngestAgent factory."""
from agent_framework import Executor
from agent_framework.azure import AzureOpenAIResponsesClient

import prompts
from tools.web import fetch_url


def create_doc_ingest_agent(client: AzureOpenAIResponsesClient) -> Executor:
    return client.as_agent(
        name="DocIngestAgent",
        instructions=prompts.DOC_INGEST,
        tools=[fetch_url],
    )
