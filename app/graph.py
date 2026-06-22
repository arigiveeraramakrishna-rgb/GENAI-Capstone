from langgraph.graph import StateGraph, END

from app.agents.compliance_agent import compliance_agent
from app.agents.decision_agent import decision_agent
from app.agents.profile_agent import profile_agent
from app.agents.risk_agent import risk_agent
from app.state import LoanState


def run_profile_node(state: LoanState):
    applicant_data = state["applicant_data"]
    profile_result = profile_agent(applicant_data)
    state["profile_analysis"] = profile_result
    return state


def run_risk_node(state: LoanState):
    applicant_data = state["applicant_data"]
    risk_result = risk_agent(applicant_data)
    state["risk_analysis"] = risk_result
    return state


def run_decision_node(state: LoanState):
    applicant_data = state["applicant_data"]
    risk_result = state["risk_analysis"]
    decision_result = decision_agent(applicant_data, risk_result)
    state["final_decision"] = decision_result
    return state


def run_compliance_node(state: LoanState):
    decision_result = state["final_decision"]
    compliance_result = compliance_agent(decision_result)
    state["compliance_action"] = compliance_result
    return state


def build_graph():
    workflow = StateGraph(LoanState)

    workflow.add_node("profile_agent", run_profile_node)
    workflow.add_node("risk_agent", run_risk_node)
    workflow.add_node("decision_agent", run_decision_node)
    workflow.add_node("compliance_agent", run_compliance_node)

    workflow.set_entry_point("profile_agent")

    workflow.add_edge("profile_agent", "risk_agent")
    workflow.add_edge("risk_agent", "decision_agent")
    workflow.add_edge("decision_agent", "compliance_agent")
    workflow.add_edge("compliance_agent", END)

    return workflow.compile()


loan_graph = build_graph()


def run_loan_process(data: dict):
    initial_state = {
        "applicant_data": data,
        "profile_analysis": {},
        "risk_analysis": {},
        "final_decision": {},
        "compliance_action": {}
    }

    result = loan_graph.invoke(initial_state)
    return result