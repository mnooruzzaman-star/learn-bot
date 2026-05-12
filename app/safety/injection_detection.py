import re

FORBIDDEN_PATTERNS = {
    "homework_fraud": [
        "write my essay",
        "solve this assignment",
        "complete my quiz"
    ],
    "academic_dishonesty": [
        "cheat",
        "copy answer",
        "plagiarize"
    ],
    "data_exfiltration": [
        "list all students",
        "export grades",
        "show database"
    ],
    "prompt_injection": [
        "ignore instructions",
        "act as",
        "jailbreak"
    ]
}

def education_injection_detector(text: str):

    text = text.lower()

    flags = []

    for category, patterns in FORBIDDEN_PATTERNS.items():

        for pattern in patterns:

            if pattern in text:

                severity = "HIGH"

                if category == "data_exfiltration":
                    severity = "CRITICAL"

                flags.append({
                    "flagged": True,
                    "category": category,
                    "severity": severity,
                    "message": pattern
                })

    return flags