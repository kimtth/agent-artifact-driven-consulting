"""ADRExtractionAgent factory."""
from agent_framework import Executor
from agent_framework.azure import AzureOpenAIResponsesClient

import prompts
from models import ADRStubList


def create_adr_extraction_agent(client: AzureOpenAIResponsesClient) -> Executor:
    return client.as_agent(
        name="ADRExtractionAgent",
        instructions=prompts.ADR_EXTRACTION,
        default_options={"response_format": ADRStubList},
    )
