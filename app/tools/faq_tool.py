from langchain_core.tools import tool


FAQS = {

    "reset password":
    "Go to account settings and click 'Reset Password'.",

    "pay fees":
    "Use the billing dashboard to complete payment.",

    "videos not loading":
    "Clear browser cache and check internet connection.",

    "certificate":
    "Certificates are generated automatically after course completion."
}


@tool
def get_faq_answer(question: str):

    """
    Get FAQ answer from FAQ database.
    """

    question = question.lower()

    for key, value in FAQS.items():

        if key in question:

            return value

    return "FAQ not found."