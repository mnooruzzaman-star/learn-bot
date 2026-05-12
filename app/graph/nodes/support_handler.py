from langchain_core.messages import (
    HumanMessage,
    SystemMessage
)

from app.graph.state import LearnBotState
from app.llm.provider import llm
from app.prompts.support_prompts import support_prompt
from app.agents.support_agent import support_agent


def support_handler(state: LearnBotState):

   
    result= support_agent.invoke({
        "issue_description": state["user_input"],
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