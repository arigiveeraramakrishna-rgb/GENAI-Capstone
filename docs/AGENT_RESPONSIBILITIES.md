# Agent Responsibilities & Contracts

## Overview

This document specifies the contract, responsibilities, inputs, outputs, and error handling for each agent in the system.

---

## Agent 1: Applicant Profile Agent

### Location
`app/agents/profile_agent.py`

### Responsibility
Analyze applicant profile and background, extracting relevant information about financial stability and risk indicators.

### Input Contract

**Receives**: `LoanState`
```python
{
    'applicant_data': {
        'applicant_id': str,
        'age': int,
        'income': float,
        'employment_type': str,
        'credit_score': int,
        'loan_amount': float,
        'tenure': int,
        'liabilities': float,
        'location': str,
        'application_timestamp': str
    }
}
```

### Processing Steps

1. **Income Analysis**
   - Calls `applicant_db.get_applicant_context()`
   - Calculates income stability score (0-10)
   - Assesses income adequacy

2. **Employment Risk Assessment**
   - Evaluates employment type
   - Maps to risk category (Low/Medium/High)
   - Considers stability factors

3. **Credit History Summary**
   - Analyzes credit score value
   - Categorizes as Good/Fair/Poor
   - Flags critical issues

4. **Data Completeness Check**
   - Verifies all fields present
   - Flags missing or problematic data
   - Identifies inconsistencies

### Output Contract

**Updates state with**:
```python
{
    'profile_analysis': {
        'income_stability_score': float,      # 0-10 scale
        'employment_risk': str,               # Low/Medium/High
        'credit_history_summary': str,        # Good/Fair/Poor
        'application_completeness_flags': [str]  # []  if complete
    }
}
```

### Success Criteria
✓ Income stability score is numeric (0-10)  
✓ Employment risk is one of: Low/Medium/High  
✓ Credit summary is one of: Good/Fair/Poor  
✓ Completeness flags is a list (may be empty)

### Error Handling

**Error**: MCP server unavailable
- **Action**: Use default values
- **Log**: "Profile agent: Using defaults due to MCP unavailability"
- **Impact**: Continue with confidence reduced

**Error**: Invalid age or income data
- **Action**: Flag in completeness_flags
- **Log**: "Profile agent: Invalid data detected"
- **Impact**: Continue, flagged for review

---

## Agent 2: Financial Risk Analysis Agent

### Location
`app/agents/risk_agent.py`

### Responsibility
Perform detailed financial risk analysis, calculating key risk metrics and detecting anomalies.

### Input Contract

**Receives**: `LoanState` with populated:
- `applicant_data`
- `profile_analysis`

**Required to have completed**: Agent 1 (Profile Agent)

### Processing Steps

1. **Risk Rules Retrieval**
   - Calls `risk_rules_db.get_risk_rules()`
   - Loads credit score thresholds
   - Loads DTI limits
   - Loads loan ratio limits

2. **DTI Calculation**
   - Formula: (Total Liabilities + New Loan Payment) / Monthly Income
   - Calculates monthly payment from tenure
   - Generates DTI ratio

3. **Credit Risk Categorization**
   - Maps credit score to risk level
   - Uses thresholds from MCP
   - Low/Medium/High categorization

4. **Loan Amount Risk**
   - Calculates loan-to-income ratio
   - Compares against thresholds
   - Low/Medium/High rating

5. **Anomaly Detection**
   - Checks for income-debt mismatches
   - Identifies inconsistent patterns
   - Flags suspicious indicators

6. **Reasoning Generation**
   - Documents each calculation step
   - Explains threshold comparisons
   - Provides audit trail

### Output Contract

**Updates state with**:
```python
{
    'risk_analysis': {
        'debt_to_income_ratio': float,        # 0.0-1.0+ value
        'credit_score_risk_level': str,       # Low/Medium/High
        'loan_amount_risk': str,              # Low/Medium/High
        'anomaly_detection': bool,            # True if anomalies found
        'reasoning': [str]                    # Array of reasoning steps
    }
}
```

### Success Criteria
✓ DTI ratio is numeric and >= 0  
✓ Credit risk is one of: Low/Medium/High  
✓ Loan risk is one of: Low/Medium/High  
✓ Anomaly detection is boolean  
✓ Reasoning array has 3+ entries  
✓ All calculations are mathematically valid

### Error Handling

**Error**: Risk rules unavailable
- **Action**: Use hardcoded default thresholds
- **Log**: "Risk agent: Using default thresholds"
- **Impact**: Continue, decision accuracy may be affected

**Error**: Division by zero (zero income)
- **Action**: Flag as anomaly, set DTI to 1.0
- **Log**: "Risk agent: Zero income detected"
- **Impact**: Likely REJECT classification

**Error**: Invalid loan amounts
- **Action**: Flag in reasoning, use absolute value
- **Log**: "Risk agent: Invalid loan amount handled"
- **Impact**: Continue with validation

---

## Agent 3: Loan Decision Agent

### Location
`app/agents/decision_agent.py`

### Responsibility
Synthesize all analyses into final loan decision, generate LLM explanations, and provide explainability.

### Input Contract

**Receives**: `LoanState` with populated:
- `applicant_data`
- `profile_analysis`
- `risk_analysis`

**Required to have completed**: Agents 1 and 2

### Processing Steps

1. **Decision Synthesis**
   - Calls `decision_synthesis.synthesize_decision()`
   - Applies decision rules
   - Returns APPROVE/REVIEW/REJECT

2. **Risk Scoring**
   - Calculates 0-10 risk score
   - Uses formula: (DTI×0.4 + Credit×0.3 + Loan×0.3)
   - Quantifies overall risk

3. **LLM Explanation Generation**
   - Calls `llm_service.generate_decision_explanation()`
   - Provides context from analyses
   - Asks for reasoning and key factors
   - Sets `llm_used=True` if successful

4. **Fallback Explanation**
   - If LLM fails, generates rule-based explanation
   - Uses decision rules and factors
   - Sets `llm_used=False`

5. **Confidence Calculation**
   - Evaluates data completeness
   - Adjusts for conflicting indicators
   - 0-1 scale confidence score

6. **Key Factors Identification**
   - Top 3-5 most influential factors
   - Explains decision drivers
   - Prioritized by impact

### Output Contract

**Updates state with**:
```python
{
    'final_decision': {
        'classification': str,                # APPROVE/REVIEW/REJECT
        'risk_score': float,                  # 0-10 scale
        'confidence_level': float,            # 0-1 scale
        'explanation': str,                   # Natural language reasoning
        'key_decision_factors': [str],        # Top factors (3-5 items)
        'llm_used': bool                      # Whether LLM was called
    }
}
```

### Success Criteria
✓ Classification is one of: APPROVE/REVIEW/REJECT  
✓ Risk score is numeric, 0-10 range  
✓ Confidence is numeric, 0-1 range  
✓ Explanation is non-empty string  
✓ Key factors array has 3-5 entries  
✓ llm_used is boolean  
✓ All fields populated

### Error Handling

**Error**: Decision rules unavailable
- **Action**: Use hardcoded decision logic
- **Log**: "Decision agent: Using backup decision logic"
- **Impact**: Continue, decisions still valid

**Error**: LLM API failure
- **Action**: Use fallback rule-based explanation
- **Log**: "Decision agent: LLM failed, using fallback"
- **Impact**: Set llm_used=False, continue

**Error**: Invalid risk calculations
- **Action**: Clamp values to valid ranges
- **Log**: "Decision agent: Risk score adjusted"
- **Impact**: Continue with adjusted values

---

## Agent 4: Compliance & Action Orchestrator

### Location
`app/agents/compliance_agent.py`

### Responsibility
Log decisions, generate audit trail, send notifications, and prepare compliance records.

### Input Contract

**Receives**: `LoanState` with ALL fields populated:
- `applicant_data`
- `profile_analysis`
- `risk_analysis`
- `final_decision`

**Required to have completed**: All agents (1-3)

### Processing Steps

1. **Case ID Generation**
   - Format: `CASE-{YYYY}-{sequence}`
   - Ensures uniqueness
   - Example: `CASE-2026-000145`

2. **Timestamp Recording**
   - Captures ISO 8601 timestamp
   - Records decision moment
   - Used for audit trail

3. **Notification Sending**
   - Calls `notification_system.send_notification()`
   - Logs decision to audit system
   - Records action taken

4. **Compliance Summary**
   - Summarizes decision for record
   - Includes key decision factors
   - Notes any manual review recommendations

5. **Audit Trail Creation**
   - Packages all decision data
   - Ready for regulatory compliance
   - Immutable record created

### Output Contract

**Updates state with**:
```python
{
    'compliance_action': {
        'action_taken': str,                  # Decision action (Approve/Review/Reject)
        'notification_sent': bool,            # Success of notification
        'case_id': str,                       # Unique identifier (CASE-YYYY-XXXXX)
        'timestamp': str,                     # ISO 8601 format
        'summary': str                        # Compliance summary
    }
}
```

### Success Criteria
✓ Action taken corresponds to decision  
✓ Notification sent is boolean  
✓ Case ID matches format CASE-YYYY-XXXXX  
✓ Timestamp is valid ISO 8601  
✓ Summary is non-empty string  
✓ All required fields present

### Error Handling

**Error**: Notification system unavailable
- **Action**: Log notification failure
- **Log**: "Compliance agent: Notification delivery failed"
- **Impact**: Set notification_sent=False, continue

**Error**: Case ID generation failure
- **Action**: Use fallback format with UUID
- **Log**: "Compliance agent: Using fallback case ID"
- **Impact**: Continue with alternative ID

**Error**: Timestamp generation failure
- **Action**: Use current server time
- **Log**: "Compliance agent: Using server timestamp"
- **Impact**: Continue with adjusted timestamp

---

## Agent Orchestration Sequence

```
1. Profile Agent
   Input: applicant_data
   Output: profile_analysis
   ↓
2. Risk Agent
   Input: applicant_data + profile_analysis
   Output: risk_analysis
   ↓
3. Decision Agent
   Input: profile_analysis + risk_analysis
   Output: final_decision
   ↓
4. Compliance Agent
   Input: ALL (complete state)
   Output: compliance_action
   ↓
Return: Complete LoanState
```

---

## State Transition Guarantees

### Each Agent Guarantees:

1. **Idempotency**: Running agent twice with same input = same output
2. **No Side Effects**: Only updates assigned state field
3. **Error Isolation**: Failures don't corrupt other fields
4. **Forward Progress**: Each agent reduces uncertainty
5. **Audit Trail**: Decisions are logged and traceable

### State Consistency Rules:

1. **No Field Rewriting**: Each agent owns exactly one output field
2. **Read-Only Input**: Agents don't modify input fields
3. **Ordered Execution**: Agents execute sequentially in defined order
4. **Complete State**: All fields must be populated before response

---

## Testing Contracts

### Unit Tests Should Verify:

**Profile Agent:**
- ✓ Income stability calculated correctly
- ✓ Employment risk mapped properly
- ✓ Credit summary accurate
- ✓ Completeness flags set when needed

**Risk Agent:**
- ✓ DTI calculated correctly
- ✓ Risk levels assigned properly
- ✓ Anomalies detected
- ✓ Reasoning provided for each step

**Decision Agent:**
- ✓ Decision classification correct
- ✓ Risk score in 0-10 range
- ✓ Confidence score in 0-1 range
- ✓ Explanation provided
- ✓ Key factors listed

**Compliance Agent:**
- ✓ Case ID unique and formatted
- ✓ Timestamp valid and recorded
- ✓ Summary comprehensive
- ✓ Notification logged

---

## Integration Testing

### End-to-End Flow:

1. Create sample LoanRequest
2. Execute full workflow
3. Verify all state fields populated
4. Check decision consistency
5. Validate audit trail
6. Confirm reproducibility

---

## Performance Characteristics

| Agent | Typical Time | Max Time | Calls MCP | Calls LLM |
|-------|--------------|----------|-----------|-----------|
| Profile | 50-100ms | 200ms | Yes | No |
| Risk | 100-150ms | 300ms | Yes | No |
| Decision | 500-1000ms | 2000ms | Yes | Yes |
| Compliance | 50-100ms | 200ms | Yes | No |
| **Total** | **700-1350ms** | **2700ms** | - | - |

---

## Data Contracts (Pydantic Models)

### ProfileAnalysis
```python
{
    "income_stability_score": 0.0,  # float, 0-10
    "employment_risk": "Low",        # Literal["Low", "Medium", "High"]
    "credit_history_summary": "Good", # Literal["Good", "Fair", "Poor"]
    "application_completeness_flags": []  # list[str]
}
```

### RiskAnalysis
```python
{
    "debt_to_income_ratio": 0.42,
    "credit_score_risk_level": "Low",
    "loan_amount_risk": "Medium",
    "anomaly_detection": False,
    "reasoning": ["reason1", "reason2"]
}
```

### FinalDecision
```python
{
    "classification": "REVIEW",
    "risk_score": 5.2,
    "confidence_level": 0.87,
    "explanation": "...",
    "key_decision_factors": ["factor1", "factor2"],
    "llm_used": True
}
```

### ComplianceAction
```python
{
    "action_taken": "Review",
    "notification_sent": True,
    "case_id": "CASE-2026-000145",
    "timestamp": "2026-06-21T10:30:45.123456Z",
    "summary": "..."
}
```

---

**Last Updated**: 2026-06-21  
**Contract Version**: 1.0.0
