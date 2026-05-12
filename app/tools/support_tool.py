from langchain.tools import tool

@tool
def create_support_ticket(issue: str):
    """
    Create support ticket for student issue.

    Args:
        issue: user issue description

    Returns:
        support ticket details
    """

    return {
        "ticket_id": "LS-8821",
        "priority": "MEDIUM",
        "estimated_resolution": "24 hours"
    }