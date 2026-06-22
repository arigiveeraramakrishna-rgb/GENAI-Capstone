# System Architecture: Agentic AI Loan Approval System

## Executive Summary

The Agentic AI Loan Approval System is a distributed, microservices-based architecture that leverages multi-agent AI orchestration to automate loan application analysis. The system uses LangGraph to coordinate four independent, domain-specialized agents that collectively analyze loan applications and produce explainable, auditable decisions.

---

## 1. System Architecture Overview

### 1.1 Layered Architecture

```
┌─────────────────────────────────────────────┐
│         Presentation Layer                  │
│  Streamlit Chatbot UI (Port 8501)          │
└──────────────────┬──────────────────────────┘
                   │ HTTP (JSON)
                   ↓
┌─────────────────────────────────────────────┐
│      Microservice Layer                     │
│  FastAPI REST API (Port 8001)              │
│  - Input Validation                        │
│  - Request Routing                         │
│  - Response Formatting                     │
└──────────────────┬──────────────────────────┘
                   │ Function Call
                   ↓
┌─────────────────────────────────────────────┐
│     Orchestration Layer                     │
│  LangGraph Workflow Engine                 │
│  - State Management                        │
│  - Agent Coordination                      │
│  - Error Handling                          │
└──────────────────┬──────────────────────────┘
                   │
    ┌──────────────┼──────────────┬────────────────┐
    │              │              │                │
    ↓              ↓              ↓                ↓
┌────────┐   ┌──────────┐   ┌──────────┐   ┌──────────────┐
│Profile │   │ Financial│   │ Decision │   │ Compliance   │
│ Agent  │   │  Risk    │   │  Agent   │   │  & Action    │
│        │   │ Agent    │   │          │   │  Orchestrator│
└───┬────┘   └────┬─────┘   └────┬─────┘   └──────┬───────┘
    │             │              │                 │
    ↓             ↓              ↓                 ↓
┌────────┐   ┌──────────┐   ┌──────────┐   ┌──────────────┐
│Applicant│   │Risk Rules│   │ Decision │   │Notification │
│   DB    │   │   DB     │   │Synthesis │   │  System      │
│ (MCP)   │   │  (MCP)   │   │  (MCP)   │   │   (MCP)      │
└────────┘   └──────────┘   └────┬─────┘   └──────────────┘
                               │ calls
                               ↓
                          ┌──────────┐
                          │ Claude   │
                          │ Sonnet   │
                          │ 4.6 API  │
                          └──────────┘
```

### 1.2 Key Components

| Component | Type | Responsibility |
|-----------|------|-----------------|
| **Streamlit UI** | Frontend | User interaction, form submission, result display |
| **FastAPI App** | Microservice | REST API, request validation, response formatting |
| **LangGraph Engine** | Orchestration | Workflow management, state coordination, agent invocation |
| **4 Agents** | AI Services | Domain-specific analysis and decision-making |
| **MCP Servers** | Data Providers | Context, rules, logic, and actions for agents |
| **Claude LLM** | External Service | Reasoning and explanation generation |

---

## 2. Agent Architecture

### 2.1 Agent Roles & Responsibilities

#### **Agent 1: Applicant Profile Agent**
- **Location**: `app/agents/profile_agent.py`
- **MCP Server**: `ApplicantDB` (app/mcp_servers/applicant_db.py)
- **Input**: LoanRequest (applicant data)
- **Processing**:
  - Calls MCP server to get applicant context
  - Analyzes income stability patterns
  - Assesses employment risk
  - Reviews credit history summary
  - Flags data completeness issues
- **Output**: ProfileAnalysis
  ```python
  {
    "income_stability_score": float,      # 0-10 scale
    "employment_risk": str,               # Low/Medium/High
    "credit_history_summary": str,        # Good/Fair/Poor
    "application_completeness_flags": []  # Missing fields if any
  }
  ```

#### **Agent 2: Financial Risk Analysis Agent**
- **Location**: `app/agents/risk_agent.py`
- **MCP Server**: `RiskRulesDB` (app/mcp_servers/risk_rules_db.py)
- **Input**: Profile Analysis + Applicant Data
- **Processing**:
  - Retrieves risk thresholds from MCP
  - Calculates Debt-to-Income ratio
  - Assesses credit score risk category
  - Evaluates loan amount risk
  - Detects anomalies
  - Generates reasoning chain
- **Output**: RiskAnalysis
  ```python
  {
    "debt_to_income_ratio": float,        # DTI value
    "credit_score_risk_level": str,       # Low/Medium/High
    "loan_amount_risk": str,              # Low/Medium/High
    "anomaly_detection": bool,            # Red flags present
    "reasoning": [str, ...]               # Step-by-step analysis
  }
  ```

#### **Agent 3: Loan Decision Agent**
- **Location**: `app/agents/decision_agent.py`
- **MCP Servers**: 
  - `DecisionSynthesis` (app/mcp_servers/decision_synthesis.py)
  - `LLMService` (app/llm_service.py)
- **Input**: Risk Analysis + Profile Analysis
- **Processing**:
  - Calls decision synthesis MCP for rule-based classification
  - Calls Claude LLM for detailed explanations
  - Calculates confidence score
  - Identifies key decision factors
  - Synthesizes final decision
- **Output**: FinalDecision
  ```python
  {
    "classification": str,                # APPROVE/REVIEW/REJECT
    "risk_score": float,                  # 0-10 scale
    "confidence_level": float,            # 0-1 (probability)
    "explanation": str,                   # LLM-generated reasoning
    "key_decision_factors": [str, ...],   # Main influencers
    "llm_used": bool                      # Whether LLM was called
  }
  ```

#### **Agent 4: Compliance & Action Orchestrator**
- **Location**: `app/agents/compliance_agent.py`
- **MCP Server**: `NotificationSystem` (app/mcp_servers/notification_system.py)
- **Input**: Final Decision + All Previous Analyses
- **Processing**:
  - Generates unique case ID
  - Records timestamp
  - Calls notification system to log action
  - Creates compliance summary
  - Prepares audit trail
- **Output**: ComplianceAction
  ```python
  {
    "action_taken": str,                  # Decision action
    "notification_sent": bool,            # Notification status
    "case_id": str,                       # Unique case identifier
    "timestamp": str,                     # ISO format timestamp
    "summary": str                        # Compliance summary
  }
  ```

### 2.2 Agent Execution Flow

```
User Input (Streamlit)
        │
        ↓
FastAPI Receives POST /loan
        │
        ↓
LoanGraph.run_loan_process() starts
        │
        ↓
┌─────────────────────────────────────────┐
│ STEP 1: Profile Agent Executes         │
│ - Input: LoanRequest                   │
│ - Calls: applicant_db MCP server      │
│ - Output: profile_analysis             │
│ - State: applicant_data → populated    │
└─────────────────────────────────────────┘
        │
        ↓
┌─────────────────────────────────────────┐
│ STEP 2: Risk Agent Executes             │
│ - Input: profile_analysis               │
│ - Calls: risk_rules_db MCP server      │
│ - Output: risk_analysis                 │
│ - State: profile_analysis → populated   │
└─────────────────────────────────────────┘
        │
        ↓
┌─────────────────────────────────────────┐
│ STEP 3: Decision Agent Executes         │
│ - Input: risk_analysis + profile_data   │
│ - Calls: decision_synthesis MCP +       │
│         Claude LLM API                  │
│ - Output: final_decision                │
│ - State: risk_analysis → populated      │
└─────────────────────────────────────────┘
        │
        ↓
┌─────────────────────────────────────────┐
│ STEP 4: Compliance Agent Executes       │
│ - Input: final_decision + all data      │
│ - Calls: notification_system MCP        │
│ - Output: compliance_action             │
│ - State: final_decision → populated     │
└─────────────────────────────────────────┘
        │
        ↓
Return Complete State (LoanState)
        │
        ↓
FastAPI Formats Response
        │
        ↓
Streamlit Displays Results
```

---

## 3. Data Flow Architecture

### 3.1 Loan State (LoanState TypedDict)

The LoanState is the central state object that flows through all agents:

```python
LoanState = TypedDict(
    'LoanState',
    {
        'applicant_data': LoanRequest,         # Original input
        'profile_analysis': ProfileAnalysis,   # Agent 1 output
        'risk_analysis': RiskAnalysis,         # Agent 2 output
        'final_decision': FinalDecision,       # Agent 3 output
        'compliance_action': ComplianceAction, # Agent 4 output
    }
)
```

### 3.2 Request Journey

```
Streamlit Form
├─ Age
├─ Income
├─ Credit Score
├─ Loan Amount
├─ Tenure
├─ Employment Type
├─ Existing Liabilities
├─ Location
├─ Applicant ID
└─ Timestamp
        │
        ↓ JSON Serialization
        │
    LoanRequest (Pydantic)
        │
        ↓ FastAPI Validation
        │
    app/main.py:evaluate_loan()
        │
        ↓ Graph Execution
        │
    LoanGraph.run_loan_process(data)
        │
        ↓ LangGraph State Management
        │
    Serialized LoanState (JSON)
        │
        ↓ HTTP Response
        │
    Streamlit Display
```

### 3.3 Agent Data Passing

Each agent receives the current state and updates it:

```
State Input → Agent → MCP Call → Processing → State Output
   └─────────────────────────────────────────────────────┘
                    Sequential Chain
```

---

## 4. MCP Server Architecture

### 4.1 MCP Servers Overview

MCP (Model Context Protocol) servers provide standardized interfaces for agents to access data and logic:

| Server | Purpose | Tools | Implementation |
|--------|---------|-------|-----------------|
| **ApplicantDB** | Applicant profile context | `get_applicant_context()` | Rule-based analysis |
| **RiskRulesDB** | Risk thresholds and rules | `get_risk_rules()` | Configuration provider |
| **DecisionSynthesis** | Loan decision logic | `synthesize_decision()` | Rule engine |
| **NotificationSystem** | Action logging | `send_notification()` | Audit logger |

### 4.2 MCP Server Implementation Pattern

Each MCP server follows a consistent pattern:

```python
# MCP Server Pattern
class MCPServer:
    def __init__(self):
        self.rules = self._load_rules()
    
    def tool_function(self, **params):
        # 1. Validate inputs
        # 2. Apply business logic
        # 3. Return structured output
        return result

# Usage in Agent
def agent_function(state: LoanState):
    mcp_server = MCPServer()
    result = mcp_server.tool_function(
        applicant_id=state['applicant_data']['applicant_id'],
        ...
    )
    state['output_field'] = result
    return state
```

---

## 5. LLM Integration

### 5.1 Claude LLM Service

**Location**: `app/llm_service.py`

The LLM service provides:
1. **Decision Explanation**: Generates human-readable reasoning for loan decisions
2. **Key Factors Identification**: Identifies the most influential decision factors
3. **Graceful Fallback**: Returns rule-based explanations if API fails

### 5.2 LLM Prompt Strategy

```
System Prompt:
"You are a financial AI expert analyzing loan applications..."

User Prompt:
{
  "applicant_data": {...},
  "profile_analysis": {...},
  "risk_analysis": {...},
  "initial_decision": "REVIEW"
}

Response:
{
  "explanation": "Based on DTI ratio of 0.42 and credit score of 720...",
  "key_factors": [
    "DTI above preferred threshold",
    "Average credit score",
    ...
  ]
}
```

### 5.3 Error Handling

```
Try LLM Call
    │
    ├─ Success → Return LLM Response
    │
    └─ Failure (API error, timeout, invalid key)
        │
        ├─ Log Error
        ├─ Set llm_used = False
        └─ Return Rule-Based Fallback Explanation
```

---

## 6. API Design

### 6.1 FastAPI Endpoints

**Health Check**
```
GET /
Response: {"status": "healthy", "message": "..."}
```

**Loan Evaluation**
```
POST /loan
Content-Type: application/json

Request Body: LoanRequest (Pydantic model)
Response Body: LoanState (All analyses + decision)
```

### 6.2 Request Validation

Pydantic automatically validates:
- Required fields presence
- Data types (int, str, float, datetime)
- Value ranges
- Format (e.g., timestamp ISO format)

Invalid requests return 422 Unprocessable Entity with field-level errors.

---

## 7. Execution Guarantees

### 7.1 Sequential Execution

Agents execute strictly sequentially:
- Agent 1 completes before Agent 2 starts
- Agent 2 completes before Agent 3 starts
- Agent 3 completes before Agent 4 starts

This ensures:
- Proper data dependencies
- Predictable state transitions
- Clear audit trail

### 7.2 State Consistency

Each agent:
- Reads the current state
- Performs operations
- Updates exactly one field
- Returns modified state

---

## 8. Decision Logic

### 8.1 Loan Classification Algorithm

```python
def classify_loan(profile, risk):
    # Hard rejects
    if risk['credit_score_risk_level'] == 'Critical' or \
       risk['debt_to_income_ratio'] > 0.6:
        return "REJECT"
    
    # Manual review triggers
    if risk['debt_to_income_ratio'] > 0.4 or \
       risk['loan_amount_risk'] == 'High':
        return "REVIEW"
    
    # Default approval
    return "APPROVE"
```

### 8.2 Risk Scoring

```
Risk Score = (DTI * 0.4) + (CreditRisk * 0.3) + (LoanRisk * 0.3)

Where:
- DTI: Debt-to-Income ratio (0-1 scale)
- CreditRisk: 0 (Low) → 10 (High)
- LoanRisk: 0 (Low) → 10 (High)

Result: 0-10 scale
```

---

## 9. Error Handling Strategy

### 9.1 Error Types & Handling

| Error Type | Cause | Handling | User Impact |
|------------|-------|----------|------------|
| Validation Error | Invalid input | Return 422 | User sees field errors |
| API Error (Anthropic) | Network/credentials | Fallback to rules | Decision still generated |
| MCP Error | Data source failure | Use defaults | Reduced confidence |
| Logic Error | Agent code bug | Log & escalate | Manual review flagged |

### 9.2 Error Recovery

```
Operation
    │
    ├─ Success → Continue
    │
    └─ Failure
        ├─ Is Recoverable?
        │   ├─ Yes → Use Fallback
        │   └─ No → Log Error
        └─ Log for Audit
            └─ Return Graceful Response
```

---

## 10. Scalability Considerations

### 10.1 Horizontal Scaling

```
Load Balancer (nginx)
    │
    ├─ FastAPI Instance 1 (Port 8001)
    ├─ FastAPI Instance 2 (Port 8002)
    ├─ FastAPI Instance 3 (Port 8003)
    └─ ...
```

Each instance is stateless and can process requests independently.

### 10.2 Performance Optimization

- **Caching**: Risk thresholds cached in memory
- **Connection Pooling**: Reuse API connections
- **Async Processing**: Streamlit UI doesn't block on API calls
- **Batch Processing**: Process multiple loans efficiently

---

## 11. Audit & Compliance

### 11.1 Audit Trail

Every decision is recorded with:
- Unique Case ID
- Timestamp (ISO 8601)
- Complete decision reasoning
- All input data
- Risk scores and factors
- LLM explanations (if used)

### 11.2 Explainability

Each decision includes:
1. **Classification**: Approve/Review/Reject
2. **Risk Score**: Quantified risk (0-10)
3. **Confidence Level**: Model confidence (0-1)
4. **Key Factors**: Top 3-5 influencing factors
5. **Explanation**: Natural language reasoning
6. **Reasoning Chain**: Step-by-step analysis from Risk Agent

---

## 12. Security Architecture

### 12.1 API Security

- **Input Validation**: Pydantic models prevent injection
- **CORS**: Configured for trusted origins
- **Rate Limiting**: Optional request throttling
- **Authentication**: API key validation (future enhancement)

### 12.2 Data Security

- **Credentials**: Stored in `.env`, excluded from git
- **Sensitive Fields**: Not logged in production
- **Data Residency**: Compliance with data localization rules
- **Encryption**: HTTPS/TLS for all communications

---

## 13. Deployment Architecture

### 13.1 Docker Deployment

```
Docker Host
├─ api container
│  ├─ FastAPI app (port 8001)
│  ├─ Python runtime
│  └─ Dependencies
└─ ui container
   ├─ Streamlit app (port 8501)
   ├─ Python runtime
   └─ Dependencies
```

### 13.2 Environment-Specific Config

```
Development:
- Mock mode: False (real API)
- Debug: True
- Log level: DEBUG

Production:
- Mock mode: False (real API)
- Debug: False
- Log level: WARNING
- Rate limiting: Enabled
```

---

## 14. System Characteristics

| Characteristic | Value |
|----------------|-------|
| **Agent Count** | 4 (specialized) |
| **Sequential Steps** | 4 |
| **Concurrent Agents** | 0 (sequential by design) |
| **MCP Servers** | 4 |
| **External APIs** | 1 (Anthropic Claude) |
| **State Fields** | 5 |
| **Decision Classes** | 3 (Approve, Review, Reject) |
| **Typical Response Time** | 1-3 seconds |

---

## 15. Technology Decisions

### Why LangGraph?
- Explicit state management
- Visual graph definition
- Built for multi-step workflows
- Native support for conditional routing

### Why MCP?
- Standardized agent communication
- Easy to extend with new data sources
- Modular design
- Clear contracts between components

### Why Claude Sonnet 4.6?
- Balanced performance and cost
- Excellent reasoning capabilities
- Reliable for financial analysis
- Strong explainability

### Why Streamlit?
- Rapid UI development
- Built for data applications
- Interactive widgets
- No frontend framework needed

### Why FastAPI?
- High performance
- Automatic API documentation
- Pydantic integration
- Easy to scale

---

## Conclusion

This architecture provides a scalable, maintainable, and auditable foundation for agentic AI-powered loan approvals. The separation of concerns, clear data flow, and comprehensive error handling ensure production-readiness and regulatory compliance.

**Last Updated**: 2026-06-21  
**Architecture Version**: 1.0.0
