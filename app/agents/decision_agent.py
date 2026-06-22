from app.mcp_servers.decision_synthesis import synthesize_decision
from app.llm_service import generate_decision_explanation

def decision_agent(data, risk_result):
    base_result = synthesize_decision(data, risk_result)

    llm_result = generate_decision_explanation(data, risk_result, base_result)

    return {
        "classification": base_result["classification"],
        "risk_score": base_result["risk_score"],
        "confidence_level": base_result["confidence_level"],
        "key_decision_factors": llm_result["key_decision_factors"],
        "explanation": llm_result["explanation"],
        "llm_used": llm_result["llm_used"]
    }
