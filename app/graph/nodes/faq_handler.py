from langchain_core.messages import (
    HumanMessage,
    SystemMessage
)

from app.graph.state import LearnBotState
from app.llm.provider import llm
from app.prompts.faq_prompts import faq_prompt
from app.agents.faq_agent import faq_agent


def faq_handler(state: LearnBotState):

    result = faq_agent.invoke({
        "query": state["user_input"],
         "messages": [

            {
                "role": "user",
                "content": state["user_input"]
            }
        ]
    })

    return {
        "agent_response":
        result["messages"][-1].content
    }