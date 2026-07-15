import os
from dotenv import load_dotenv

load_dotenv()

USE_GEMINI = False
client = None

try:
    from google import genai

    api_key = os.getenv("GEMINI_API_KEY")

    if api_key:
        client = genai.Client(api_key=api_key)
        USE_GEMINI = True

except Exception:
    USE_GEMINI = False


def generate_fallback_summary(customer_id, risk_score, risk_level, reasons):
    """
    Generates a professional summary without using an LLM.
    """

    reason_text = ", ".join(reasons)

    if risk_level == "High":
        action = (
            "Immediate compliance review and enhanced due diligence "
            "are recommended."
        )

    elif risk_level == "Medium":
        action = (
            "Monitor future transactions and perform additional verification."
        )

    else:
        action = (
            "Continue routine monitoring."
        )

    summary = (
        f"Customer {customer_id} has been classified as "
        f"{risk_level} Risk with a risk score of {risk_score}. "
        f"The key risk indicators identified are: {reason_text}. "
        f"{action}"
    )

    return summary


def generate_ai_summary(customer_id, risk_score, risk_level, reasons):
    """
    Try Gemini first.
    If Gemini fails, return fallback summary.
    """

    if USE_GEMINI:

        try:

            prompt = f"""
You are a Financial Compliance Analyst.

Customer ID: {customer_id}

Risk Score: {risk_score}

Risk Level: {risk_level}

Reasons:
{chr(10).join("- " + r for r in reasons)}

Generate a professional compliance summary.
Keep it below 120 words.
Recommend an action.
"""

            response = client.models.generate_content(
                model="gemini-2.5-flash-lite",
                contents=prompt,
            )

            return response.text.strip()

        except Exception:

            return generate_fallback_summary(
                customer_id,
                risk_score,
                risk_level,
                reasons,
            )

    return generate_fallback_summary(
        customer_id,
        risk_score,
        risk_level,
        reasons,
    )