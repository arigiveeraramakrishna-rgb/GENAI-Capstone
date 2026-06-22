# Complete Execution Guide - Step by Step

## ✅ Pre-Check: Everything is Ready!

- ✅ Python 3.12 installed
- ✅ .env file created with API key
- ✅ All project files present
- ✅ Requirements.txt ready

---

## 🚀 Option 1: Docker (Recommended - Easiest)

### Command 1: Build and Start All Services

```bash
docker-compose up --build
```

**What happens:**
- Downloads Python image
- Installs all dependencies
- Builds FastAPI backend
- Builds Streamlit frontend
- Starts both services

**Expected output:**
```
api_1   | INFO:     Uvicorn running on http://0.0.0.0:8001
ui_1    | You can now view your Streamlit app in your browser.
ui_1    | Local URL: http://localhost:8501
```

**Time:** 3-5 minutes (first run)

### Step 1: Open Streamlit UI
- 🌐 Visit: **http://localhost:8501**
- You'll see the loan application form

### Step 2: Submit a Test Loan
Fill in the form:
```
Applicant ID: TEST001
Age: 35
Income: 75000
Employment: Salaried
Credit Score: 720
Loan Amount: 300000
Tenure: 20
Liabilities: 50000
Location: NYC
```
Click **Submit** → See decision!

### To Stop Services
```bash
docker-compose down
```

---

## 🚀 Option 2: Local Installation (Full Control)

### Step 1: Create Virtual Environment

```bash
python3 -m venv venv
```

**Verify:** You should see `venv/` folder created

---

### Step 2: Activate Virtual Environment

**On macOS/Linux:**
```bash
source venv/bin/activate
```

**On Windows (PowerShell):**
```bash
.\venv\Scripts\Activate.ps1
```

**On Windows (CMD):**
```bash
venv\Scripts\activate.bat
```

**Verify:** Your terminal should show `(venv)` at the start of the line

---

### Step 3: Upgrade pip

```bash
pip install --upgrade pip setuptools wheel
```

---

### Step 4: Install All Dependencies

```bash
pip install -r requirements.txt
```

**What it installs:**
- FastAPI, Uvicorn (backend)
- Streamlit (frontend)
- LangGraph, LangChain (orchestration)
- Anthropic SDK (Claude API)
- pytest (testing)
- And 40+ more dependencies

**Expected:** Should finish in 2-3 minutes

**Verify:** Type this to check all installed:
```bash
pip list | head -20
```

---

### Step 5: Start FastAPI Backend

**Open Terminal 1** and run:
```bash
uvicorn app.main:app --reload --port 8001
```

**Expected output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8001
INFO:     Application startup complete
```

**Verify:** Open http://localhost:8001 in browser
You should see: `{"status": "healthy", ...}`

---

### Step 6: Start Streamlit Frontend

**Open Terminal 2** (keep Terminal 1 running) and run:
```bash
streamlit run ui/streamlit_app.py
```

**Expected output:**
```
You can now view your Streamlit app in your browser.
Local URL: http://localhost:8501
```

---

### Step 7: Submit Test Loan

1. Go to **http://localhost:8501**
2. Fill the form (same as Option 1)
3. Click **Submit**
4. See decision with reasoning!

---

## 🚀 Option 3: Using Makefile (Simplest)

If you have `make` installed:

### Step 1: Install Dependencies
```bash
make install
```

### Step 2: Run Backend and Frontend
```bash
make run-backend    # Terminal 1
make run-frontend   # Terminal 2
```

### To see all available commands:
```bash
make help
```

---

## 🧪 Run Tests (Optional but Recommended)

### Test 1: Run All Tests

```bash
pytest
```

**Expected:** Should see 50+ tests passing ✅

### Test 2: Run with Coverage

```bash
pytest --cov=app --cov-report=html
```

**View report:** Open `htmlcov/index.html` in browser

### Test 3: Run Specific Tests

```bash
pytest tests/test_api.py -v         # API tests only
pytest tests/test_integration.py -v # Integration tests
pytest -m unit -v                   # Unit tests
```

---

## 🔍 Test Different Loan Cases

Once running, try these on the Streamlit UI:

### Case 1: APPROVE (Strong Profile)
```
Age: 45
Income: 120000
Employment: Salaried
Credit: 780
Loan: 300000
Liabilities: 20000
→ Expected: APPROVE ✅
```

### Case 2: REVIEW (Mixed Signals)
```
Age: 28
Income: 50000
Employment: Self-Employed
Credit: 680
Loan: 400000
Liabilities: 80000
→ Expected: REVIEW 🔍
```

### Case 3: REJECT (Poor Profile)
```
Age: 55
Income: 40000
Employment: Unemployed
Credit: 520
Loan: 500000
Liabilities: 150000
→ Expected: REJECT ❌
```

---

## 🔧 Troubleshooting

### Issue: Port 8001 Already in Use

**Solution:**
```bash
# Use different port
uvicorn app.main:app --reload --port 8002
```

---

### Issue: Port 8501 Already in Use

**Solution:**
```bash
# Streamlit will auto-choose, or specify:
streamlit run ui/streamlit_app.py --server.port 8502
```

---

### Issue: "ModuleNotFoundError: No module named 'fastapi'"

**Solution:**
```bash
# Make sure venv is activated
source venv/bin/activate  # macOS/Linux
# or
.\venv\Scripts\activate.bat  # Windows

# Then reinstall
pip install -r requirements.txt
```

---

### Issue: "ANTHROPIC_API_KEY not found"

**Solution:**
```bash
# Verify .env file exists and has the key
cat .env

# Or check if it's set
echo $ANTHROPIC_API_KEY
```

---

### Issue: Docker Build Fails

**Solution:**
```bash
# Clean up old containers
docker-compose down -v

# Rebuild
docker-compose up --build
```

---

## 📊 Check API Directly (Without UI)

### Health Check
```bash
curl http://localhost:8001/
```

**Response:**
```json
{
  "status": "healthy",
  "message": "Agentic AI Loan Approval System is running",
  "version": "1.0.0",
  "environment": "development"
}
```

---

### Submit Loan via API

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

**Response:** Complete decision with reasoning

---

### View API Documentation

Go to: **http://localhost:8001/docs**

You'll see interactive Swagger UI with all endpoints!

---

## 📈 Monitor Application

### Check Backend Logs

Terminal 1 (where FastAPI is running) will show:
```
INFO:     Received loan application from TEST001
INFO:     Loan processing completed for TEST001
```

### Check Frontend Logs

Terminal 2 (where Streamlit is running) will show:
```
2026-06-21 23:30:45.123 INFO: Loan application submitted
```

---

## 🛠️ Code Quality Checks

### Check Code Style
```bash
make lint
```

### Format Code Automatically
```bash
make format
```

### Run All Checks
```bash
make lint
make test
```

---

## 📚 Documentation to Read

After running, explore:

1. **QUICK_START.md** - 30-second overview
2. **README.md** - Full project guide
3. **docs/ARCHITECTURE.md** - System design
4. **docs/API.md** - API specifications
5. **docs/DECISION_LOGIC.md** - How decisions are made

---

## ✅ Success Checklist

After following above steps, verify:

- [x] Backend running on http://localhost:8001
- [x] Frontend running on http://localhost:8501
- [x] Can submit loan via Streamlit UI
- [x] Get decision with reasoning
- [x] API docs at http://localhost:8001/docs
- [x] Tests passing with `pytest`

---

## 🎯 Quick Command Reference

```bash
# Setup
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run (choose one option)
docker-compose up --build          # Option 1: Docker
uvicorn app.main:app --reload      # Option 2: Backend only
streamlit run ui/streamlit_app.py  # Option 2: Frontend only
make run-backend                   # Option 3: Makefile

# Test
pytest                             # Run all tests
make test                          # Via Makefile
pytest --cov=app                   # With coverage

# Quality
make lint                          # Check code
make format                        # Format code

# Stop
docker-compose down                # Stop Docker services
Ctrl+C                            # Stop local services
```

---

## 🎓 Next Steps

1. **✅ Get it Running** - Follow one of the options above
2. **✅ Test It** - Submit loan applications
3. **✅ Explore Code** - Check app/agents/ directory
4. **✅ Read Docs** - Understand architecture
5. **✅ Modify Code** - Try changing decision thresholds

---

## 🆘 Need Help?

Check these files in order:
1. **QUICK_START.md** - Fast answers
2. **README.md** - Complete guide
3. **docs/SETUP.md** - Detailed setup
4. **docs/ARCHITECTURE.md** - System design
5. **DEPLOYMENT.md** - Advanced topics

---

**Ready to start?** → Pick Option 1, 2, or 3 above and follow the steps! 🚀

