from app.graph.state import LearnBotState

from app.agents.course_agent import (
    course_agent
)


def course_handler(state: LearnBotState):

    result = course_agent.invoke({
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