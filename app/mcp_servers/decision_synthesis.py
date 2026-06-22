def synthesize_decision(data, risk_result):
    dti = risk_result["debt_to_income_ratio"]
    credit_score = data["credit_score"]

    if credit_score < 600 or dti > 0.6:
        classification = "Reject"
        risk_score = 85
        confidence_level = "High"
        key_factors = ["Low credit score or very high DTI"]
    elif dti > 0.4 or risk_result["loan_amount_risk"] == "High":
        classification = "Review"
        risk_score = 60
        confidence_level = "Medium"
        key_factors = ["Borderline DTI or elevated loan amount risk"]
    else:
        classification = "Approve"
        risk_score = 25
        confidence_level = "High"
        key_factors = ["Healthy DTI and acceptable credit score"]

    return {
        "classification": classification,
        "risk_score": risk_score,
        "confidence_level": confidence_level,
        "key_decision_factors": key_factors
    }