# 🚀 START HERE - Complete Instructions to Run Your Project

## ✅ System Status: ALL SYSTEMS GO!

Your project is **fully configured and ready to run**.

- ✅ Python 3.12 installed
- ✅ .env file created with API key
- ✅ All 16 application files present
- ✅ 4 test files ready
- ✅ 6 documentation files included
- ✅ Docker configured
- ✅ Makefile ready

---

## 🎯 Choose Your Path

### 🐳 Path 1: Docker (Most Reliable) - **RECOMMENDED**
- ✅ Easiest setup
- ✅ No dependency conflicts
- ✅ Closest to production
- **Time: 3-5 minutes**

### 💻 Path 2: Local Installation (Full Control)
- ✅ Direct access to code
- ✅ Faster development
- ✅ More control
- **Time: 5-10 minutes**

### ⚡ Path 3: Using Makefile (Simplest)
- ✅ One-command setup
- ✅ Minimal complexity
- ✅ Easy switching
- **Time: 5-10 minutes**

---

## 🐳 PATH 1: DOCKER (Recommended - Copy/Paste These Commands)

### Command 1: Navigate to project
```bash
cd /home/ubuntu/Desktop/GenAI/loan-project
```

### Command 2: Start everything
```bash
docker-compose up --build
```

Wait for output:
```
api  | INFO:     Uvicorn running on http://0.0.0.0:8001
ui   | You can now view your Streamlit app in your browser.
ui   | Local URL: http://localhost:8501
```

### ✅ Done! Open Your Browser

1. **Frontend (Loan Application Form)**
   - 🌐 Go to: **http://localhost:8501**

2. **Backend API Docs**
   - 📚 Go to: **http://localhost:8001/docs**

### To Stop
```bash
docker-compose down
```

---

## 💻 PATH 2: LOCAL INSTALLATION (Copy/Paste These Commands in Order)

### Step 1: Navigate to project
```bash
cd /home/ubuntu/Desktop/GenAI/loan-project
```

### Step 2: Create virtual environment
```bash
python3 -m venv venv
```

### Step 3: Activate virtual environment

**macOS/Linux:**
```bash
source venv/bin/activate
```

**Windows (PowerShell):**
```bash
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```bash
venv\Scripts\activate.bat
```

### Step 4: Upgrade pip
```bash
pip install --upgrade pip setuptools wheel
```

### Step 5: Install dependencies
```bash
pip install -r requirements.txt
```

**Wait until it finishes (2-3 minutes)**

### Step 6: Start backend (Terminal 1)
```bash
uvicorn app.main:app --reload --port 8001
```

**Wait for:**
```
INFO:     Uvicorn running on http://127.0.0.1:8001
```

### Step 7: Start frontend (Terminal 2 - Keep Terminal 1 running!)
```bash
streamlit run ui/streamlit_app.py
```

**Wait for:**
```
Local URL: http://localhost:8501
```

### ✅ Done! Open Your Browser

1. **Frontend**: http://localhost:8501
2. **API Docs**: http://localhost:8001/docs

### To Stop
```bash
Ctrl+C  # In both terminals
```

---

## ⚡ PATH 3: USING MAKEFILE (Copy/Paste These Commands)

### Prerequisites (One time only)
```bash
# Check if make is installed
make --version

# If not installed:
# Ubuntu/Debian: sudo apt-get install make
# macOS: brew install make
# Windows: choco install make
```

### Step 1: Install dependencies
```bash
make install
```

### Step 2: Start backend (Terminal 1)
```bash
make run-backend
```

### Step 3: Start frontend (Terminal 2)
```bash
make run-frontend
```

### ✅ Done! Open Your Browser

1. **Frontend**: http://localhost:8501
2. **API Docs**: http://localhost:8001/docs

### To Stop
```bash
Ctrl+C  # In both terminals
```

### See all available commands
```bash
make help
```

---

## 📋 Test Your Installation

### Quick Health Check
```bash
curl http://localhost:8001/
```

**Should return:**
```json
{
  "status": "healthy",
  "message": "Agentic AI Loan Approval System is running",
  "version": "1.0.0",
  "environment": "development"
}
```

---

## 💡 First Loan Application (Via Streamlit UI)

### Step 1: Go to http://localhost:8501

### Step 2: Fill the form with test data

```
Applicant ID: TEST001
Age: 35
Income: $75,000
Employment Type: Salaried
Credit Score: 720
Loan Amount: $300,000
Tenure: 20 years
Existing Liabilities: $50,000
Location: NYC
Application Timestamp: (auto-filled)
```

### Step 3: Click "Submit Loan Application"

### Step 4: See Results!

You'll see:
- ✅ **Applicant Analysis** (income stability, employment risk)
- ✅ **Risk Analysis** (DTI ratio, credit risk, anomalies)
- ✅ **Final Decision** (APPROVE/REVIEW/REJECT with reasoning)
- ✅ **Compliance Summary** (case ID, audit trail)

---

## 🧪 Run Tests (Optional)

### Run all tests
```bash
pytest
```

**Expected:** 50+ tests pass ✅

### Run with coverage
```bash
pytest --cov=app --cov-report=html
```

**View report:** Open `htmlcov/index.html` in your browser

### Run specific tests
```bash
pytest tests/test_api.py -v          # API tests
pytest tests/test_integration.py -v  # Workflow tests
pytest -m unit -v                    # Unit tests only
```

---

## 🔄 Try Different Loan Cases

### Case 1: Will APPROVE
```
Age: 45
Income: $120,000
Employment: Salaried
Credit: 780 (Excellent)
Loan: $300,000
Liabilities: $20,000
→ Expected: APPROVE ✅
```

### Case 2: Will REVIEW
```
Age: 28
Income: $50,000
Employment: Self-Employed
Credit: 680 (Fair)
Loan: $400,000
Liabilities: $80,000
→ Expected: REVIEW 🔍
```

### Case 3: Will REJECT
```
Age: 55
Income: $40,000
Employment: Unemployed
Credit: 520 (Poor)
Loan: $500,000
Liabilities: $150,000
→ Expected: REJECT ❌
```

---

## 🆘 Troubleshooting

### Problem: Port 8001 Already in Use
```bash
# Use different port
uvicorn app.main:app --reload --port 8002
```

### Problem: Port 8501 Already in Use
```bash
# Streamlit will auto-choose next available port
streamlit run ui/streamlit_app.py
```

### Problem: "No module named 'fastapi'"
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Problem: Docker build fails
```bash
# Clean everything and rebuild
docker-compose down -v
docker-compose up --build
```

### Problem: API key not working
```bash
# Verify it's in .env file
cat .env | grep ANTHROPIC_API_KEY

# Should show: ANTHROPIC_API_KEY=sk-...
```

---

## 📚 Documentation Files (In Order of Importance)

1. **EXECUTION_GUIDE.md** ← Read this for detailed step-by-step
2. **QUICK_START.md** ← 30-second overview
3. **README.md** ← Complete project guide
4. **docs/ARCHITECTURE.md** ← How it's designed
5. **docs/API.md** ← API specifications
6. **docs/DECISION_LOGIC.md** ← How decisions are made

---

## 🎯 Your Next Steps

1. ✅ **Pick a path** (Docker/Local/Makefile) above
2. ✅ **Copy and paste the commands** into your terminal
3. ✅ **Open http://localhost:8501**
4. ✅ **Submit a test loan**
5. ✅ **See the decision!**

---

## 💬 Quick Reference - Common Commands

```bash
# Setup
docker-compose up --build              # Docker setup
python3 -m venv venv && source venv/bin/activate  # Local setup
make install                           # Makefile setup

# Run
docker-compose up                      # Docker run
uvicorn app.main:app --reload         # Backend only
streamlit run ui/streamlit_app.py     # Frontend only
make run-backend && make run-frontend  # Both via Makefile

# Test
pytest                                 # Run all tests
pytest --cov=app                       # With coverage
pytest -v tests/test_api.py           # Specific tests

# Quality
make lint                              # Check code style
make format                            # Format code
make test                              # Run all tests via Makefile

# Stop
docker-compose down                    # Stop Docker
Ctrl+C                                # Stop local servers

# Check
curl http://localhost:8001/            # API health
http://localhost:8501                 # Streamlit UI
http://localhost:8001/docs            # API documentation
```

---

## ✨ You're All Set!

Everything is configured and ready. Pick one of the 3 paths above and follow the commands. You'll have the application running in minutes! 🚀

**Questions?** Check EXECUTION_GUIDE.md for detailed explanations.

---

**Last Updated**: 2026-06-21  
**Status**: ✅ READY TO RUN
