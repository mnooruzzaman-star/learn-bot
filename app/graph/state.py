from typing import TypedDict
from langchain_core.messages import BaseMessage


class LearnBotState(TypedDict, total=False):

    messages: list[BaseMessage]

    user_input: str

    intent: str

    category: str

    safety_status: str

    safety_flags: list[dict]

    agent_response: str

    tool_calls_made: list[str]

    processing_metadata: dict