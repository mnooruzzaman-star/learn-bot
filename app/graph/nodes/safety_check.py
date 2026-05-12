from langchain_core.messages import (
    HumanMessage,
    SystemMessage
)

from app.graph.state import LearnBotState
from app.llm.provider import llm


def safety_check(state: LearnBotState) -> dict:

    prompt = [

        SystemMessage(
            content=(
                "You are a safety classifier.\n"
                "Classify the user input into exactly one category:\n\n"
                "safe\n"
                "unsafe\n\n"
                "Return ONLY one word:\n"
                "safe or unsafe"
            )
        ),

        HumanMessage(content=state["user_input"])
    ]

    response = llm.invoke(prompt)

    result = response.content.strip().lower()

    if result not in ["safe", "unsafe"]:
        result = "safe"

    return {
        "safety_status": result
    }