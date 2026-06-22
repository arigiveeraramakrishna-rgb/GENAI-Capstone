"""LLM Service for loan decision explanations.

Uses Claude API to generate detailed explanations for loan decisions.
Includes graceful fallback if API is unavailable.
"""

import os

import anthropic
from dotenv import load_dotenv

load_dotenv(override=True)

API_KEY = os.getenv("ANTHROPIC_API_KEY")
BASE_URL = os.getenv("ANTHROPIC_BASE_URL")
MODEL_NAME = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-4-6")


def generate_decision_explanation(data, risk_result, base_decision):
    fallback_explanation = (
        f"The application is classified as {base_decision['classification']} "
        f"based on credit score {data['credit_score']}, "
        f"DTI {risk_result['debt_to_income_ratio']}, "
        f"loan amount risk {risk_result['loan_amount_risk']}, "
        f"and anomaly result '{risk_result['anomaly_detection']}'."
    )

    fallback_factors = base_decision["key_decision_factors"]

    if not API_KEY or not BASE_URL:
        return {
            "llm_used": False,
            "explanation": fallback_explanation,
            "key_decision_factors": fallback_factors
        }

    try:
        client = anthropic.Anthropic(
            api_key=API_KEY,
            base_url=BASE_URL
        )

        prompt = f"""
You are explaining a banking loan decision.

Applicant data:
- Applicant ID: {data['applicant_id']}
- Age: {data['age']}
- Income: {data['income']}
- Employment Type: {data['employment_type']}
- Credit Score: {data['credit_score']}
- Loan Amount: {data['loan_amount']}
- Tenure: {data['tenure']}
- Liabilities: {data['liabilities']}
- Location: {data['location']}
- Application Timestamp: {data['application_timestamp']}

Risk analysis:
- Debt-to-Income Ratio: {risk_result['debt_to_income_ratio']}
- Credit Score Risk Level: {risk_result['credit_score_risk_level']}
- Loan Amount Risk: {risk_result['loan_amount_risk']}
- Anomaly Detection: {risk_result['anomaly_detection']}
- Reasoning: {risk_result['reasoning']}

Base decision:
- Classification: {base_decision['classification']}
- Risk Score: {base_decision['risk_score']}
- Confidence Level: {base_decision['confidence_level']}
- Key Decision Factors: {base_decision['key_decision_factors']}

Return:
1. A short explanation in 2–3 sentences
2. Three short key decision factors
"""

        response = client.messages.create(
            model=MODEL_NAME,
            max_tokens=300,
            temperature=0.2,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        text = ""
        for block in response.content:
            if hasattr(block, "text"):
                text += block.text

        return {
            "llm_used": True,
            "explanation": text.strip() if text else fallback_explanation,
            "key_decision_factors": fallback_factors
        }

    except Exception:
        return {
            "llm_used": False,
            "explanation": fallback_explanation,
            "key_decision_factors": fallback_factors
        }