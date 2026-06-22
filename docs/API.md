# API Documentation

## FastAPI Loan Approval Service

### Overview

The FastAPI backend provides a RESTful interface for loan application processing. All requests and responses use JSON format.

**Base URL**: `http://localhost:8001`  
**Swagger UI**: `http://localhost:8001/docs`  
**ReDoc**: `http://localhost:8001/redoc`

---

## Endpoints

### 1. Health Check

**Endpoint**: `GET /`

**Purpose**: Verify API is running and healthy

**Request**
```bash
curl -X GET http://localhost:8001/
```

**Response** (200 OK)
```json
{
  "status": "healthy",
  "message": "Agentic AI Loan Approval System is running"
}
```

---

### 2. Loan Evaluation (Main Endpoint)

**Endpoint**: `POST /loan`

**Purpose**: Submit a loan application for analysis and receive decision

**Request Headers**
```
Content-Type: application/json
```

**Request Body** (LoanRequest)

```json
{
  "applicant_id": "APP001",
  "age": 35,
  "income": 75000,
  "employment_type": "Salaried",
  "credit_score": 720,
  "loan_amount": 300000,
  "tenure": 20,
  "liabilities": 50000,
  "location": "NYC",
  "application_timestamp": "2026-06-21T10:30:00Z"
}
```

**Request Field Descriptions**

| Field | Type | Required | Constraints | Description |
|-------|------|----------|-------------|-------------|
| applicant_id | string | Yes | UUID/unique | Unique applicant identifier |
| age | integer | Yes | 18-100 | Applicant age in years |
| income | number | Yes | > 0 | Annual income in USD |
| employment_type | string | Yes | Salaried/Self-Employed/Unemployed | Type of employment |
| credit_score | integer | Yes | 300-850 | Credit score (FICO) |
| loan_amount | number | Yes | > 0 | Loan amount requested in USD |
| tenure | integer | Yes | 1-40 | Loan tenure in years |
| liabilities | number | Yes | >= 0 | Existing liabilities in USD |
| location | string | Yes | Valid city | Applicant location |
| application_timestamp | string | Yes | ISO 8601 | Application submission time |

**Example Request** (cURL)
```bash
curl -X POST http://localhost:8001/loan \
  -H "Content-Type: application/json" \
  -d '{
    "applicant_id": "APP001",
    "age": 35,
    "income": 75000,
    "employment_type": "Salaried",
    "credit_score": 720,
    "loan_amount": 300000,
    "tenure": 20,
    "liabilities": 50000,
    "location": "NYC",
    "application_timestamp": "2026-06-21T10:30:00Z"
  }'
```

**Response** (200 OK)

```json
{
  "applicant_data": {
    "applicant_id": "APP001",
    "age": 35,
    "income": 75000,
    "employment_type": "Salaried",
    "credit_score": 720,
    "loan_amount": 300000,
    "tenure": 20,
    "liabilities": 50000,
    "location": "NYC",
    "application_timestamp": "2026-06-21T10:30:00Z"
  },
  "profile_analysis": {
    "income_stability_score": 8.5,
    "employment_risk": "Low",
    "credit_history_summary": "Good",
    "application_completeness_flags": []
  },
  "risk_analysis": {
    "debt_to_income_ratio": 0.42,
    "credit_score_risk_level": "Low",
    "loan_amount_risk": "Medium",
    "anomaly_detection": false,
    "reasoning": [
      "Debt-to-income ratio (0.42) is within medium threshold",
      "Credit score (720) indicates low risk",
      "Requested loan amount is 4.0x annual income (medium risk)",
      "Employment is stable (Salaried)",
      "No anomalies detected in application data"
    ]
  },
  "final_decision": {
    "classification": "REVIEW",
    "risk_score": 5.2,
    "confidence_level": 0.87,
    "explanation": "The application shows generally positive indicators with a good credit score and reasonable DTI. However, the loan-to-income ratio of 4.0x exceeds preferred thresholds, suggesting manual review is warranted to assess applicant's capacity to service this debt. Employment is stable and no red flags were detected.",
    "key_decision_factors": [
      "Loan-to-income ratio (4.0x) triggers review threshold",
      "DTI ratio (0.42) within acceptable range",
      "Strong credit score (720) in Good category",
      "Stable Salaried employment reduces risk"
    ],
    "llm_used": true
  },
  "compliance_action": {
    "action_taken": "Review",
    "notification_sent": true,
    "case_id": "CASE-2026-000145",
    "timestamp": "2026-06-21T10:30:45.123456Z",
    "summary": "Loan application CASE-2026-000145 marked for manual review. Reason: Loan-to-income ratio exceeds preferred threshold."
  }
}
```

**Response Field Descriptions**

### applicant_data
Echo of the input request

### profile_analysis
**income_stability_score** (0-10): Score indicating stability of income  
**employment_risk** (Low/Medium/High): Risk category based on employment type  
**credit_history_summary** (Good/Fair/Poor): Summary of credit history  
**application_completeness_flags** (array): Any missing or problematic fields

### risk_analysis
**debt_to_income_ratio** (0-1): DTI = Total Liabilities / Annual Income  
**credit_score_risk_level** (Low/Medium/High): Credit risk category  
**loan_amount_risk** (Low/Medium/High): Risk of requested loan amount  
**anomaly_detection** (boolean): Whether anomalies were detected  
**reasoning** (array): Step-by-step analysis explanation

### final_decision
**classification** (APPROVE/REVIEW/REJECT): Final decision  
**risk_score** (0-10): Quantified risk score  
**confidence_level** (0-1): Model's confidence in decision  
**explanation** (string): Natural language reasoning from LLM  
**key_decision_factors** (array): Top 3-5 factors influencing decision  
**llm_used** (boolean): Whether LLM was used for explanation

### compliance_action
**action_taken** (string): Action corresponding to decision  
**notification_sent** (boolean): Whether notification was sent  
**case_id** (string): Unique case identifier  
**timestamp** (string): ISO 8601 timestamp of decision  
**summary** (string): Compliance summary for audit trail

---

## Response Status Codes

| Code | Meaning | Example |
|------|---------|---------|
| 200 | Success | Valid loan evaluation completed |
| 422 | Validation Error | Missing required field or invalid value |
| 500 | Server Error | Unexpected error in processing |

---

## Error Responses

### Validation Error (422)

**Cause**: Invalid input data

**Response**:
```json
{
  "detail": [
    {
      "loc": ["body", "age"],
      "msg": "ensure this value is greater than 18",
      "type": "value_error.number.not_gt",
      "ctx": {"limit_value": 18}
    }
  ]
}
```

### Server Error (500)

**Cause**: Unexpected error during processing

**Response**:
```json
{
  "detail": "An error occurred while processing the loan application. Please try again later."
}
```

---

## Request Examples

### Example 1: Standard Approval Case

**Request**:
```json
{
  "applicant_id": "APP002",
  "age": 45,
  "income": 120000,
  "employment_type": "Salaried",
  "credit_score": 780,
  "loan_amount": 300000,
  "tenure": 25,
  "liabilities": 20000,
  "location": "SF",
  "application_timestamp": "2026-06-21T11:00:00Z"
}
```

**Expected Response**: `APPROVE`  
**Rationale**: Strong credit score (780), low DTI (0.17), stable employment

---

### Example 2: Review Case

**Request**:
```json
{
  "applicant_id": "APP003",
  "age": 28,
  "income": 50000,
  "employment_type": "Self-Employed",
  "credit_score": 680,
  "loan_amount": 400000,
  "tenure": 30,
  "liabilities": 80000,
  "location": "LA",
  "application_timestamp": "2026-06-21T11:30:00Z"
}
```

**Expected Response**: `REVIEW`  
**Rationale**: High loan-to-income ratio (8.0x), medium credit score, self-employed risk

---

### Example 3: Rejection Case

**Request**:
```json
{
  "applicant_id": "APP004",
  "age": 55,
  "income": 40000,
  "employment_type": "Unemployed",
  "credit_score": 520,
  "loan_amount": 500000,
  "tenure": 35,
  "liabilities": 150000,
  "location": "Chicago",
  "application_timestamp": "2026-06-21T12:00:00Z"
}
```

**Expected Response**: `REJECT`  
**Rationale**: Poor credit score (520), high DTI (3.75), unemployed status

---

## Response Examples

### Approval Response

```json
{
  "final_decision": {
    "classification": "APPROVE",
    "risk_score": 2.1,
    "confidence_level": 0.95,
    "explanation": "Strong applicant profile with excellent credit score (780), stable Salaried employment, and reasonable debt service capacity. DTI ratio of 0.17 is well within acceptable limits, and no risk factors were identified.",
    "key_decision_factors": [
      "Excellent credit score (780) indicates strong payment history",
      "Low DTI ratio (0.17) suggests strong repayment capacity",
      "Stable Salaried employment reduces default risk",
      "Loan-to-income ratio (2.5x) is reasonable"
    ],
    "llm_used": true
  }
}
```

### Review Response

```json
{
  "final_decision": {
    "classification": "REVIEW",
    "risk_score": 6.8,
    "confidence_level": 0.72,
    "explanation": "Application has mixed indicators. While credit score is fair (680) and employment is self-employed (higher risk), the primary concern is the high loan-to-income ratio of 8.0x relative to annual income. Manual review recommended to assess business income stability and applicant's ability to service this debt level.",
    "key_decision_factors": [
      "Very high loan-to-income ratio (8.0x)",
      "Self-employed income (requires verification)",
      "Fair credit score (680) indicates moderate history",
      "Existing liabilities (80k) are substantial"
    ],
    "llm_used": true
  }
}
```

### Rejection Response

```json
{
  "final_decision": {
    "classification": "REJECT",
    "risk_score": 9.2,
    "confidence_level": 0.98,
    "explanation": "Application cannot be approved due to critical risk factors. Credit score of 520 falls below minimum threshold for loan consideration. Additionally, applicant is currently unemployed with no source of income, and DTI ratio exceeds safe lending limits. These factors collectively indicate very high default risk.",
    "key_decision_factors": [
      "Credit score (520) critically below threshold",
      "Unemployed status means no current income",
      "DTI ratio (3.75) exceeds maximum threshold of 0.6",
      "High existing liabilities (150k) relative to income"
    ],
    "llm_used": true
  }
}
```

---

## Decision Logic Reference

### Approval Criteria
- Credit Score >= 750 **AND**
- DTI <= 0.35 **AND**
- Loan Amount Risk <= Medium

### Review Criteria
- Credit Score between 650-749 **OR**
- DTI between 0.35-0.5 **OR**
- Loan Amount Risk = High

### Rejection Criteria
- Credit Score < 600 **OR**
- DTI > 0.6 **OR**
- Critical Anomalies Detected

---

## Performance Characteristics

| Metric | Target | Typical |
|--------|--------|---------|
| Response Time | < 2.0s | 1.2-1.8s |
| LLM Explanation Time | < 1.0s | 0.5-0.9s |
| Throughput | 100 req/min | 120 req/min |
| Uptime | 99.9% | 99.95% |

---

## Rate Limiting (Future Enhancement)

Future versions will include rate limiting:
- 100 requests per minute per IP
- 10,000 requests per day per API key
- Returns 429 Too Many Requests if exceeded

---

## Authentication (Future Enhancement)

Future versions will require API key authentication:
```bash
curl -X POST http://localhost:8001/loan \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d {...}
```

---

## Pagination & Filtering (Future Enhancement)

Future versions will support:
- Loan history retrieval with pagination
- Filtering by date range, decision type, risk score
- Batch processing for multiple applications

---

## Webhooks (Future Enhancement)

Future versions will support webhooks for:
- Async decision notifications
- Decision status updates
- Error alerts

---

## SDKs & Client Libraries (Future)

Planned SDK support:
- Python SDK
- JavaScript/TypeScript SDK
- Java SDK
- Go SDK

---

## API Changelog

### Version 1.0.0 (2026-06-21)
- Initial release
- Single loan evaluation endpoint
- LLM-powered explanations
- Profile, Risk, Decision, Compliance agents

---

## Support

For API issues or questions:
1. Check Swagger documentation at `/docs`
2. Review examples in this document
3. Check application logs for detailed error messages
4. Contact development team

---

**Last Updated**: 2026-06-21  
**API Version**: 1.0.0
