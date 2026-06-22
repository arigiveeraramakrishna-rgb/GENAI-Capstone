# Quick Start Guide

## 30-Second Setup

```bash
# 1. Install
pip install -r requirements.txt

# 2. Configure
cp .env.template .env
# Add your ANTHROPIC_API_KEY to .env

# 3. Run (choose one option below)
```

---

## 2 Ways to Run

### 1️⃣ **Fastest - Using Makefile**
```bash
make install
make run-backend  # Terminal 1
make run-frontend # Terminal 2
# Backend: http://localhost:8001
# Frontend: http://localhost:8501
```

### 2️⃣ **Manual - Most Control**
```bash
# Terminal 1 - Backend
uvicorn app.main:app --reload --port 8001

# Terminal 2 - Frontend
streamlit run ui/streamlit_app.py
```

---

## First Loan Application

Once running, go to **http://localhost:8501** and fill out:

- **Applicant ID**: APP001
- **Age**: 35
- **Income**: $75,000
- **Employment**: Salaried
- **Credit Score**: 720
- **Loan Amount**: $300,000
- **Tenure**: 20 years
- **Liabilities**: $50,000
- **Location**: NYC

Click **Submit** to see the decision!

---

## Test Different Cases

### Try APPROVE Case
```
Age: 45, Income: $120,000, Credit: 780
Loan: $300,000, Liabilities: $20,000
→ Should get APPROVE
```

### Try REVIEW Case
```
Age: 28, Income: $50,000, Credit: 680
Loan: $400,000, Liabilities: $80,000
→ Should get REVIEW
```

### Try REJECT Case
```
Age: 55, Income: $40,000, Credit: 520
Loan: $500,000, Liabilities: $150,000
→ Should get REJECT
```

---

## API Endpoints

### Health Check
```bash
curl http://localhost:8001/
# {"status": "healthy", ...}
```

### Submit Loan
```bash
curl -X POST http://localhost:8001/loan \
  -H "Content-Type: application/json" \
  -d '{
    "applicant_id": "TEST001",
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

### View API Docs
```
http://localhost:8001/docs
```

---

## Run Tests

```bash
# All tests
make test

# With coverage
make test-cov

# Specific category
pytest -m unit         # Unit tests only
pytest -m integration  # Integration tests only
```

---

## Code Quality

```bash
make lint              # Check code
make format            # Auto-format code
```

---

## Documentation

| File | Purpose |
|------|---------|
| `README.md` | Overview & setup |
| `ARCHITECTURE.md` | System design |
| `API.md` | API documentation |
| `SETUP.md` | Detailed setup |
| `DECISION_LOGIC.md` | Decision rules |
| `AGENT_RESPONSIBILITIES.md` | Agent specs |
| `MCP_PROTOCOL.md` | MCP servers |
| `DEPLOYMENT.md` | Production setup |
| `CAPSTONE_SUMMARY.md` | Project summary |

---

## Key Directories

```
app/          → Backend code
  agents/     → 4 specialized agents
  mcp_servers/ → Data providers
  config.py   → Settings
  logger.py   → Logging
  main.py     → FastAPI app
  graph.py    → LangGraph orchestration

ui/           → Frontend (Streamlit)

tests/        → Test suite
  test_api.py → API tests
  test_integration.py → Workflow tests

docs/         → Complete documentation
```

---

## Project Structure

**4 Agents**:
1. Profile Agent - Analyze applicant
2. Risk Agent - Calculate financial risk
3. Decision Agent - Make decision (with LLM)
4. Compliance Agent - Log & audit

**4 MCP Servers**:
1. ApplicantDB - Applicant context
2. RiskRulesDB - Risk thresholds
3. DecisionSynthesis - Decision logic
4. NotificationSystem - Audit logging

**Workflow**: Agent1 → Agent2 → Agent3 → Agent4

---

## Expected Output

When you submit a loan, you get:

```json
{
  "applicant_data": { ... input data ... },
  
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
      ...
    ]
  },
  
  "final_decision": {
    "classification": "REVIEW",
    "risk_score": 5.2,
    "confidence_level": 0.87,
    "explanation": "The application shows generally positive indicators...",
    "key_decision_factors": [
      "Loan-to-income ratio (4.0x) triggers review threshold",
      ...
    ],
    "llm_used": true
  },
  
  "compliance_action": {
    "action_taken": "Review",
    "notification_sent": true,
    "case_id": "CASE-2026-000145",
    "timestamp": "2026-06-21T10:30:45Z",
    "summary": "Loan application marked for manual review..."
  }
}
```

---

## Troubleshooting

### Port Already in Use
```bash
# Use different port
uvicorn app.main:app --port 8002
streamlit run ui/streamlit_app.py --server.port 8502
```

### API Key Missing
```bash
# Make sure .env file has:
ANTHROPIC_API_KEY=your-actual-key-here

# Test it's set:
echo $ANTHROPIC_API_KEY
```

### Tests Fail
```bash
# Make sure dependencies are installed
pip install -r requirements.txt

# Run with verbose output
pytest -vv
```

### Docker Issues
```bash
# Remove old containers
docker-compose down -v

# Rebuild
docker-compose up --build
```

---

## What to Explore

1. **Streamlit UI** - Submit loans, see decisions
2. **API Docs** - Test endpoints at `/docs`
3. **Code** - Walk through agents in `app/agents/`
4. **Tests** - Run and understand test cases
5. **Architecture** - Read `docs/ARCHITECTURE.md`

---

## Next Steps

- ✅ Run the application
- ✅ Submit test loan applications
- ✅ Explore the code
- ✅ Run tests
- ✅ Read architecture documentation
- ✅ Deploy with Docker

---

## Common Commands

```bash
# Development
make install           # Install dependencies
make run-backend       # Start backend
make run-frontend      # Start frontend
make run-all           # Show both (see output for 2 commands)

# Testing
make test              # Run all tests
make test-cov          # Coverage report

# Quality
make lint              # Check code style
make format            # Format code

# Docker
make docker-build      # Build image
make docker-up         # Start services
make docker-down       # Stop services

# Maintenance
make clean             # Clean cache
make requirements      # Update requirements.txt
```

---

## Support

- Read docs in `/docs` folder
- Check README.md for overview
- Run tests to verify setup: `make test`
- Check logs for errors

---

**Ready to go!** 🚀

Start with: `docker-compose up --build` or `make run-all`

Then visit: http://localhost:8501

