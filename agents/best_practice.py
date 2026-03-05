"""BestPracticeAgent factory."""
from agent_framework import Executor
from agent_framework.azure import AzureOpenAIResponsesClient

import prompts
from models import ADREntryList


def create_best_practice_agent(client: AzureOpenAIResponsesClient) -> Executor:
    # FileAgentSkillsProvider is intentionally omitted: its load_skill tool call
    # conflicts with response_format structured output in the workflow context.
    # The adr-normalization rules are inlined into the BEST_PRACTICE prompt instead.
    return client.as_agent(
        name="BestPracticeAgent",
        instructions=prompts.BEST_PRACTICE,
        default_options={"response_format": ADREntryList},
    )
