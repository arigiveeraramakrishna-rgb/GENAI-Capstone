def get_applicant_context(applicant_id, data):
    completeness_flags = {
        "missing_age": data.get("age") is None,
        "missing_income": data.get("income") is None,
        "missing_credit_score": data.get("credit_score") is None,
        "missing_location": data.get("location") in [None, ""]
    }

    if data["employment_type"] == "Full-time":
        employment_risk = "Low Risk"
    elif data["employment_type"] == "Self-employed":
        employment_risk = "Medium Risk"
    else:
        employment_risk = "High Risk"

    if data["income"] > 800000:
        income_stability_score = 0.9
    elif data["income"] > 400000:
        income_stability_score = 0.7
    else:
        income_stability_score = 0.4

    if data["credit_score"] >= 750:
        credit_history_summary = "Strong credit history"
    elif data["credit_score"] >= 650:
        credit_history_summary = "Moderate credit history"
    else:
        credit_history_summary = "Weak credit history"

    return {
        "income_stability_score": income_stability_score,
        "employment_risk": employment_risk,
        "credit_history_summary": credit_history_summary,
        "application_completeness_flags": completeness_flags
    }