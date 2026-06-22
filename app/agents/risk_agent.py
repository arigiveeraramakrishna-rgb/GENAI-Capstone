from app.mcp_servers.risk_rules_db import get_risk_rules

def risk_agent(data):
    rules = get_risk_rules()

    monthly_income = data["income"] / 12
    emi = data["loan_amount"] / data["tenure"]
    dti = (data["liabilities"] + emi) / monthly_income

    # Credit score risk level
    if data["credit_score"] >= rules["credit_low_risk_min"]:
        credit_score_risk_level = "Low"
    elif data["credit_score"] >= rules["credit_medium_risk_min"]:
        credit_score_risk_level = "Medium"
    else:
        credit_score_risk_level = "High"

    # DTI risk
    if dti <= rules["dti_low_max"]:
        dti_risk = "Low"
    elif dti <= rules["dti_medium_max"]:
        dti_risk = "Medium"
    else:
        dti_risk = "High"

    # Loan amount risk
    loan_income_ratio = data["loan_amount"] / data["income"]
    if loan_income_ratio > rules["loan_income_ratio_high"]:
        loan_amount_risk = "High"
    elif loan_income_ratio > 1.0:
        loan_amount_risk = "Medium"
    else:
        loan_amount_risk = "Low"

    # Simple anomaly detection
    anomaly_detection = "No anomaly"
    if data["age"] < 21 and data["loan_amount"] > 1000000:
        anomaly_detection = "High loan amount for young applicant"
    elif data["income"] < 300000 and data["loan_amount"] > 1000000:
        anomaly_detection = "Loan amount unusually high compared to income"

    reasoning = [
        f"DTI is {round(dti, 2)}",
        f"Credit score risk is {credit_score_risk_level}",
        f"Loan amount risk is {loan_amount_risk}",
        f"Anomaly detection result: {anomaly_detection}"
    ]

    return {
        "debt_to_income_ratio": round(dti, 2),
        "credit_score_risk_level": credit_score_risk_level,
        "loan_amount_risk": loan_amount_risk,
        "anomaly_detection": anomaly_detection,
        "reasoning": reasoning
    }