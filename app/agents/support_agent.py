from langchain.agents import create_agent

from app.llm.provider import llm

from app.prompts.support_prompts import support_prompt
from app.tools.support_tool import create_support_ticket


support_agent = create_agent(

    model=llm,

    tools=[
        create_support_ticket
    ],

    system_prompt=support_prompt.format(issue_description="Not getting properly")
)