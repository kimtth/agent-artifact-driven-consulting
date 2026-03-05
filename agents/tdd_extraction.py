"""TDDExtractionAgent factory."""
from agent_framework import Executor
from agent_framework.azure import AzureOpenAIResponsesClient

import prompts
from models import TDDEntryList


def create_tdd_extraction_agent(client: AzureOpenAIResponsesClient) -> Executor:
    return client.as_agent(
        name="TDDExtractionAgent",
        instructions=prompts.TDD_EXTRACTION,
        default_options={"response_format": TDDEntryList},
    )
