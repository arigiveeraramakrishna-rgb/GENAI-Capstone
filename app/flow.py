from app.agents.profile_agent import profile_agent
from app.agents.risk_agent import risk_agent
from app.agents.decision_agent import decision_agent
from app.agents.compliance_agent import compliance_agent

def run_loan_process(data):

    profile_result = profile_agent(data)
    risk_result = risk_agent(data)
    decision_result = decision_agent(data, risk_result)
    compliance_result = compliance_agent(decision_result)

    return {
        "profile_analysis": profile_result,
        "risk_analysis": risk_result,
        "final_decision": decision_result,
        "compliance_action": compliance_result
    }