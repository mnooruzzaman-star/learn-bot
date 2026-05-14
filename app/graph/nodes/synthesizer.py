from langchain_core.messages import (
    HumanMessage,
    SystemMessage
)

from app.graph.state import LearnBotState
from app.llm.provider import llm


def synthesizer(state: LearnBotState):

    prompt = [

        SystemMessage(
            content=(
                "You are LearnBot Response Synthesizer.\n\n"

                "Your responsibilities:\n"
                "- Improve readability\n"
                "- Format response professionally\n"
                "- Make explanations clean\n"
                "- Preserve technical accuracy\n"
                "- Remove repetition\n"
                "- Use markdown formatting\n"
                "- Make response user friendly\n"
                "- Keep educational tone\n"
                "- Keep spacing compact and clean\n"
                "- Avoid excessive blank lines\n"
                "- Avoid unnecessary paragraph breaks\n"
                "- Final output should be in the same language as the input"
            )
        ),

        HumanMessage(
            content=state["agent_response"]
        )
    ]

    response = llm.invoke(prompt)

    return {
        "agent_response": response.content
    }