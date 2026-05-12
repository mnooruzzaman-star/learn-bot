from langchain.tools import tool

@tool
def get_course_info(course_name: str):
    """
    Get course information.

    Args:
        course_name: course title

    Returns:
        course metadata
    """

    return {
        "title": "Advanced Python",
        "description": "Async + FastAPI + AI",
        "prerequisites": ["Python Basics"],
        "modules": 12
    }

@tool
def check_enrollment_status(student_id: str):
    """
    Check enrollment progress.

    Args:
        student_id: student identifier

    Returns:
        enrollment data
    """

    return {
        "active": True,
        "completion": "72%",
        "certificate_date": "2026-06-01"
    }