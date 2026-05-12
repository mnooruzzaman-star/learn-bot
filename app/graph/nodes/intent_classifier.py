from langchain_core.messages import (
    HumanMessage,
    SystemMessage
)

from app.graph.state import LearnBotState
from app.llm.provider import llm


def intent_classifier(state: LearnBotState) -> dict:

    prompt = [

        SystemMessage(
            content=(
                "You are an intent classifier for LearnBot.\n\n"

                "Classify the user request into exactly one intent:\n\n"

                "course\n"
                "support\n"
                "faq\n\n"

                "Definitions:\n"

                "course = asking about learning content, roadmap, tutorials, AI, coding, LangGraph, FastAPI, Python.\n"

                "support = refunds, payments, account issues, subscriptions.\n"

                "faq = greetings, general questions, non-course discussion.\n\n"

                "Return ONLY one word:\n"
                "course, support, or faq"
            )
        ),

        HumanMessage(content=state["user_input"])
    ]

    response = llm.invoke(prompt)

    intent = response.content.strip().lower()

    if intent not in [
        "course",
        "support",
        "faq"
    ]:
        intent = "faq"

    return {
        "intent": intent
    }