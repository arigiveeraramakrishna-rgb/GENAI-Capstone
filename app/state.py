from typing import TypedDict, Dict, Any

class LoanState(TypedDict):
    applicant_data: Dict[str, Any]
    profile_analysis: Dict[str, Any]
    risk_analysis: Dict[str, Any]
    final_decision: Dict[str, Any]
    compliance_action: Dict[str, Any]