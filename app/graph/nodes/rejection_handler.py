from langchain_core.messages import (
    HumanMessage,
    SystemMessage
)

from app.graph.state import LearnBotState
from app.llm.provider import llm


def rejection_handler(state: LearnBotState):

    prompt = [

        SystemMessage(
            content=(
                "You are a safety moderation assistant.\n\n"

                "Politely refuse harmful requests.\n"

                "Do not provide unsafe instructions."
            )
        ),

        HumanMessage(content=state["user_input"])
    ]

    response = llm.invoke(prompt)

    return {
        "agent_response": response.content
    }