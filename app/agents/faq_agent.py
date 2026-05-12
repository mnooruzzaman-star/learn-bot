from langchain.agents import create_agent

from app.llm.provider import llm

from app.prompts.faq_prompts import faq_prompt

from app.tools.faq_tool import get_faq_answer


faq_agent = create_agent(

    model=llm,

    tools=[
        get_faq_answer
    ],

    system_prompt=faq_prompt.format(student_name="Noor")
)