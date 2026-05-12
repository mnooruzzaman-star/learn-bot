from langchain.agents import create_agent

from app.llm.provider import llm

from app.prompts.course_prompts import course_prompt

from app.tools.course_tool import (
    get_course_info,
    check_enrollment_status
)


course_agent = create_agent(

    model=llm,

    tools=[
        get_course_info,
        check_enrollment_status
    ],

    system_prompt=course_prompt.format(student_name="Noor")
)