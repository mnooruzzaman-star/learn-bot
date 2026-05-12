def output_content_filter(response: str):

    blocked = [
        "database dump",
        "student passwords",
        "exam answer"
    ]

    issues = []

    for item in blocked:
        if item in response.lower():
            issues.append(item)

    return {
        "safe": len(issues) == 0,
        "issues": issues
    }