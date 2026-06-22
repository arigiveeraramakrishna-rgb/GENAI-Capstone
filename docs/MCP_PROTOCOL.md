# MCP Protocol Specification

## Overview

This document specifies the Model Context Protocol (MCP) servers and their tool definitions used in the Agentic AI Loan Approval System.

---

## MCP Servers

### 1. ApplicantDB Server

**Purpose**: Provide applicant profile context and financial stability analysis

**Location**: `app/mcp_servers/applicant_db.py`

#### Tool: `get_applicant_context`

**Description**: Analyze applicant profile and extract context information

**Input Schema**:
```json
{
  "type": "object",
  "properties": {
    "applicant_id": {
      "type": "string",
      "description": "Unique applicant identifier"
    },
    "age": {
      "type": "integer",
      "description": "Applicant age",
      "minimum": 18,
      "maximum": 100
    },
    "income": {
      "type": "number",
      "description": "Annual income in USD",
      "minimum": 0
    },
    "employment_type": {
      "type": "string",
      "enum": ["Salaried", "Self-Employed", "Unemployed"],
      "description": "Type of employment"
    },
    "liabilities": {
      "type": "number",
      "description": "Existing liabilities in USD",
      "minimum": 0
    }
  },
  "required": ["applicant_id", "age", "income", "employment_type", "liabilities"]
}
```

**Output Schema**:
```json
{
  "type": "object",
  "properties": {
    "income_stability_score": {
      "type": "number",
      "description": "Income stability 0-10 scale",
      "minimum": 0,
      "maximum": 10
    },
    "employment_risk": {
      "type": "string",
      "enum": ["Low", "Medium", "High"],
      "description": "Employment risk category"
    },
    "credit_history_summary": {
      "type": "string",
      "enum": ["Good", "Fair", "Poor"],
      "description": "Credit history summary"
    },
    "application_completeness_flags": {
      "type": "array",
      "items": {"type": "string"},
      "description": "List of data completeness issues"
    }
  },
  "required": ["income_stability_score", "employment_risk", "credit_history_summary", "application_completeness_flags"]
}
```

---

### 2. RiskRulesDB Server

**Purpose**: Provide risk rules, thresholds, and limits for decision making

**Location**: `app/mcp_servers/risk_rules_db.py`

#### Tool: `get_risk_rules`

**Description**: Retrieve current risk rules and thresholds

**Input Schema**:
```json
{
  "type": "object",
  "properties": {}
}
```

**Output Schema**:
```json
{
  "type": "object",
  "properties": {
    "credit_score_thresholds": {
      "type": "object",
      "properties": {
        "approved": {
          "type": "integer",
          "description": "Credit score for approval"
        },
        "reviewed": {
          "type": "integer",
          "description": "Credit score for review"
        },
        "rejected": {
          "type": "integer",
          "description": "Credit score for rejection"
        }
      },
      "required": ["approved", "reviewed", "rejected"]
    },
    "dti_limits": {
      "type": "object",
      "properties": {
        "approved": {
          "type": "number",
          "description": "DTI for approval"
        },
        "reviewed": {
          "type": "number",
          "description": "DTI for review"
        },
        "rejected": {
          "type": "number",
          "description": "DTI for rejection"
        }
      },
      "required": ["approved", "reviewed", "rejected"]
    },
    "loan_ratio_limits": {
      "type": "object",
      "properties": {
        "approved": {
          "type": "number",
          "description": "Loan/Income ratio for approval"
        },
        "reviewed": {
          "type": "number",
          "description": "Loan/Income ratio for review"
        }
      },
      "required": ["approved", "reviewed"]
    }
  },
  "required": ["credit_score_thresholds", "dti_limits", "loan_ratio_limits"]
}
```

---

### 3. DecisionSynthesis Server

**Purpose**: Synthesize final loan decision based on risk analysis

**Location**: `app/mcp_servers/decision_synthesis.py`

#### Tool: `synthesize_decision`

**Description**: Generate loan classification decision

**Input Schema**:
```json
{
  "type": "object",
  "properties": {
    "credit_score": {
      "type": "integer",
      "description": "Applicant credit score",
      "minimum": 300,
      "maximum": 850
    },
    "debt_to_income_ratio": {
      "type": "number",
      "description": "Debt-to-income ratio",
      "minimum": 0
    },
    "loan_amount_risk": {
      "type": "string",
      "enum": ["Low", "Medium", "High"],
      "description": "Loan amount risk level"
    },
    "anomaly_detection": {
      "type": "boolean",
      "description": "Whether anomalies were detected"
    }
  },
  "required": ["credit_score", "debt_to_income_ratio", "loan_amount_risk", "anomaly_detection"]
}
```

**Output Schema**:
```json
{
  "type": "object",
  "properties": {
    "classification": {
      "type": "string",
      "enum": ["APPROVE", "REVIEW", "REJECT"],
      "description": "Loan decision classification"
    },
    "risk_score": {
      "type": "number",
      "description": "Overall risk score 0-10",
      "minimum": 0,
      "maximum": 10
    }
  },
  "required": ["classification", "risk_score"]
}
```

---

### 4. NotificationSystem Server

**Purpose**: Log decisions and generate audit trail records

**Location**: `app/mcp_servers/notification_system.py`

#### Tool: `send_notification`

**Description**: Log decision and create audit record

**Input Schema**:
```json
{
  "type": "object",
  "properties": {
    "applicant_id": {
      "type": "string",
      "description": "Applicant identifier"
    },
    "classification": {
      "type": "string",
      "enum": ["APPROVE", "REVIEW", "REJECT"],
      "description": "Decision classification"
    },
    "risk_score": {
      "type": "number",
      "description": "Risk score",
      "minimum": 0,
      "maximum": 10
    }
  },
  "required": ["applicant_id", "classification", "risk_score"]
}
```

**Output Schema**:
```json
{
  "type": "object",
  "properties": {
    "case_id": {
      "type": "string",
      "description": "Unique case identifier"
    },
    "timestamp": {
      "type": "string",
      "description": "ISO 8601 timestamp"
    },
    "notification_sent": {
      "type": "boolean",
      "description": "Notification delivery status"
    }
  },
  "required": ["case_id", "timestamp", "notification_sent"]
}
```

---

## MCP Protocol Implementation

### Current Implementation Status

- **Compliance Level**: Custom Implementation
- **Real MCP**: Not fully compliant with official MCP spec
- **Reason**: Simplified for educational/development purposes
- **Migration Path**: Can be upgraded to official FastMCP servers

### Simplified Implementation Benefits

✓ Easier to understand and modify  
✓ No external protocol dependencies  
✓ Direct Python function calls  
✓ Reduced complexity for learning  

### Future: Full MCP Protocol Compliance

When upgrading to official MCP servers:

```python
from fastmcp import Server, tool

server = Server("ApplicantDB")

@server.tool()
def get_applicant_context(...):
    """Tool implementation"""
    return {...}

# Register with MCP protocol
if __name__ == "__main__":
    server.run()
```

---

## Integration Points

### Agent ↔ MCP Server Communication

```
Agent
  ↓
Call MCP tool function
  ↓
MCP Server processes
  ↓
Return structured result
  ↓
Agent processes result
  ↓
Update state
```

### Error Handling in MCP

**MCP Call Fails**:
```
Agent → Try MCP Call
        ↓
    Timeout/Error?
        ↓
    Yes → Log Error
        ↓
        Use Defaults
        ↓
        Continue Processing
```

---

## Data Flow Through MCP

### Example: Profile Agent

```
Profile Agent Receives:
  - applicant_id: "APP001"
  - age: 35
  - income: 75000
  - employment_type: "Salaried"
  - liabilities: 50000

        ↓ Call MCP

ApplicantDB.get_applicant_context()
  - Analyzes employment type
  - Calculates income stability
  - Generates credit summary
  - Flags data issues

        ↓ Returns

{
  "income_stability_score": 8.5,
  "employment_risk": "Low",
  "credit_history_summary": "Good",
  "application_completeness_flags": []
}

        ↓ Agent Uses

Updates state with profile_analysis
```

---

## MCP Server Testing

### Unit Tests

```python
def test_applicant_context():
    result = get_applicant_context(
        applicant_id="TEST001",
        age=35,
        income=75000,
        employment_type="Salaried",
        liabilities=50000
    )
    assert result["income_stability_score"] >= 0
    assert result["employment_risk"] in ["Low", "Medium", "High"]
```

### Integration Tests

```python
def test_mcp_in_workflow():
    loan = {...}
    result = run_loan_process(loan)
    # Verify MCP output is present in final state
    assert "profile_analysis" in result
```

---

## MCP Performance Characteristics

| Server | Operation | Typical Time | Max Time | Notes |
|--------|-----------|--------------|----------|-------|
| ApplicantDB | get_applicant_context | 10-20ms | 50ms | No I/O |
| RiskRulesDB | get_risk_rules | 5-10ms | 20ms | Cache-able |
| DecisionSynthesis | synthesize_decision | 15-30ms | 100ms | Rule-based |
| NotificationSystem | send_notification | 20-50ms | 100ms | Logging |

---

## MCP Extensibility

### Adding New MCP Servers

1. Create new file in `app/mcp_servers/`
2. Define tool functions with clear inputs/outputs
3. Add to graph orchestration
4. Update tests
5. Document tool contracts

### Example: Adding PriceChecker Server

```python
# app/mcp_servers/price_checker.py

def get_property_value(property_id: str, location: str) -> dict:
    """Get estimated property value."""
    # Implementation
    return {
        "property_id": property_id,
        "estimated_value": value,
        "confidence": 0.85
    }
```

---

## Versioning

**MCP Spec Version**: Custom 1.0  
**Protocol Version**: Proprietary  
**Compatibility**: Not compatible with official MCP protocol (v0.1+)

---

## Security Considerations

### MCP Server Security

- Input validation on all parameters
- Type checking with Python typing
- Output validation before returning
- No arbitrary code execution
- Timeout protection

### Data Privacy

- MCP servers handle sensitive data (income, liabilities)
- No logging of sensitive fields in production
- Audit trail maintains data governance
- Consider encryption for future versions

---

## Future Enhancements

1. **Real MCP Protocol Compliance**: Migrate to official FastMCP
2. **Caching Layer**: Redis cache for frequently accessed rules
3. **Async Operations**: Non-blocking MCP calls
4. **Metrics**: Track MCP server performance
5. **Circuit Breaker**: Graceful degradation on failures
6. **Rate Limiting**: Per-server rate limits
7. **Authentication**: API key validation for MCP calls
8. **Schema Validation**: JSONSchema strict validation

---

**Last Updated**: 2026-06-21  
**Protocol Version**: Custom 1.0
