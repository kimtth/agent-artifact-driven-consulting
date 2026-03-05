"""PRDExtractionAgent factory."""
from agent_framework import Executor
from agent_framework.azure import AzureOpenAIResponsesClient

import prompts
from models import PRDEntryList


def create_prd_extraction_agent(client: AzureOpenAIResponsesClient) -> Executor:
    return client.as_agent(
        name="PRDExtractionAgent",
        instructions=prompts.PRD_EXTRACTION,
        default_options={"response_format": PRDEntryList},
    )
