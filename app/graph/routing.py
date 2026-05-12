from app.graph.state import LearnBotState


def safety_router(state: LearnBotState):

    if state.get("safety_status") == "unsafe":
        return "unsafe"

    return "safe"


def intent_router(state: LearnBotState):

    intent = state.get("intent")

    if intent == "course":
        return "course"

    if intent == "support":
        return "support"

    return "faq"