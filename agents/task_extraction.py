"""TaskExtractionAgent factory."""
from agent_framework import Executor
from agent_framework.azure import AzureOpenAIResponsesClient

import prompts
from models import TaskList


def create_task_extraction_agent(client: AzureOpenAIResponsesClient) -> Executor:
    return client.as_agent(
        name="TaskExtractionAgent",
        instructions=prompts.TASK_EXTRACTION,
        default_options={"response_format": TaskList},
    )
