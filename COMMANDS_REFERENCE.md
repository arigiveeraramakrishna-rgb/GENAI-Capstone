# 📋 Complete Commands Reference

Copy and paste these commands exactly as shown.

---

## 🐳 DOCKER PATH (Recommended - Fastest)

### One Command to Rule Them All

```bash
cd /home/ubuntu/Desktop/GenAI/loan-project && docker-compose up --build
```

**That's it!** 

- Wait 3-5 minutes
- See API running at port 8001
- See UI running at port 8501
- Open http://localhost:8501

### To Stop
```bash
docker-compose down
```

---

## 💻 LOCAL INSTALLATION PATH

### Command 1: Navigate
```bash
cd /home/ubuntu/Desktop/GenAI/loan-project
```

### Command 2: Create Virtual Environment
```bash
python3 -m venv venv
```

### Command 3: Activate Virtual Environment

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

### Command 4: Upgrade pip
```bash
pip install --upgrade pip setuptools wheel
```

### Command 5: Install Dependencies
```bash
pip install -r requirements.txt
```

**Wait 2-3 minutes...**

### Command 6: Start Backend (Open Terminal 1)
```bash
uvicorn app.main:app --reload --port 8001
```

**Keep this running!**

### Command 7: Start Frontend (Open Terminal 2)
```bash
streamlit run ui/streamlit_app.py
```

**Open browser to:** http://localhost:8501

### To Stop
```bash
Ctrl+C
# Press in both terminals
```

---

## ⚡ MAKEFILE PATH

### Command 1: Install Dependencies
```bash
make install
```

### Command 2: Start Backend (Terminal 1)
```bash
make run-backend
```

### Command 3: Start Frontend (Terminal 2)
```bash
make run-frontend
```

**Open browser to:** http://localhost:8501

### To Stop
```bash
Ctrl+C
# Press in both terminals
```

### See All Commands
```bash
make help
```

---

## 🧪 TESTING COMMANDS

### Run All Tests
```bash
pytest
```

### Run Tests with Coverage
```bash
pytest --cov=app --cov-report=html
```

### Run Specific Test File
```bash
pytest tests/test_api.py -v
```

### Run Unit Tests Only
```bash
pytest -m unit -v
```

### Run Integration Tests Only
```bash
pytest -m integration -v
```

### View Coverage Report
```bash
# After running pytest --cov=app --cov-report=html
open htmlcov/index.html
# or
firefox htmlcov/index.html
```

---

## 🔍 VERIFICATION COMMANDS

### Check Python Version
```bash
python3 --version
```

### Check pip Version
```bash
pip --version
```

### Check API Health
```bash
curl http://localhost:8001/
```

### Check if Port 8001 is Available
```bash
lsof -i :8001
```

### Check if Port 8501 is Available
```bash
lsof -i :8501
```

### List Installed Packages
```bash
pip list | head -20
```

### Show API Documentation
```bash
# Open in browser: http://localhost:8001/docs
```

---

## 🔧 TROUBLESHOOTING COMMANDS

### Kill Process on Port 8001
```bash
lsof -ti:8001 | xargs kill -9
```

### Kill Process on Port 8501
```bash
lsof -ti:8501 | xargs kill -9
```

### Remove Virtual Environment
```bash
rm -rf venv
```

### Clean Docker
```bash
docker-compose down -v
```

### Remove All Docker Containers
```bash
docker stop $(docker ps -aq)
docker rm $(docker ps -aq)
```

### Check .env File
```bash
cat .env
```

### Check if API Key is Set
```bash
echo $ANTHROPIC_API_KEY
```

---

## ✨ CODE QUALITY COMMANDS

### Run Linters
```bash
make lint
```

### Format Code Automatically
```bash
make format
```

### Run All Quality Checks
```bash
make lint && make test && make format
```

### Check with flake8
```bash
flake8 app/ ui/ tests/ --max-line-length=100
```

### Check with black
```bash
black --check app/ ui/ tests/
```

### Check imports with isort
```bash
isort --check-only app/ ui/ tests/
```

### Type check with mypy
```bash
mypy app/ --ignore-missing-imports
```

---

## 📚 DOCUMENTATION COMMANDS

### Read Quick Start
```bash
cat QUICK_START.md
# or open in editor
```

### Read Start Here
```bash
cat START_HERE.md
```

### Read Execution Guide
```bash
cat EXECUTION_GUIDE.md
```

### Read Full README
```bash
cat README.md
```

### Read Architecture
```bash
cat docs/ARCHITECTURE.md
```

### List All Documentation
```bash
ls -la docs/
ls -la *.md
```

---

## 🌐 ACCESS POINTS AFTER RUNNING

### Frontend (Loan Application)
```
http://localhost:8501
```

### API Documentation (Swagger)
```
http://localhost:8001/docs
```

### API Documentation (ReDoc)
```
http://localhost:8001/redoc
```

### Health Check Endpoint
```
http://localhost:8001/
```

### Readiness Check
```
curl http://localhost:8001/health/ready
```

### Liveness Check
```
curl http://localhost:8001/health/live
```

---

## 📤 SUBMIT LOAN VIA API (Advanced)

### Simple Health Check
```bash
curl http://localhost:8001/
```

### Submit Loan Application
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

### Submit via Python
```python
import requests

response = requests.post(
    "http://localhost:8001/loan",
    json={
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
    }
)

print(response.json())
```

---

## 🔄 USEFUL ALIASES (Optional)

Add these to your `.bashrc` or `.zshrc`:

```bash
# Loan project shortcuts
alias loan-start="cd /home/ubuntu/Desktop/GenAI/loan-project && docker-compose up --build"
alias loan-stop="docker-compose down"
alias loan-test="pytest"
alias loan-lint="make lint"
```

Then use:
```bash
loan-start  # Start project
loan-stop   # Stop project
loan-test   # Run tests
loan-lint   # Check code
```

---

## 📊 QUICK COMMAND CHEATSHEET

```bash
# SETUP
docker-compose up --build              # Docker setup
python3 -m venv venv && source venv/bin/activate  # Local setup
pip install -r requirements.txt        # Install deps
make install                           # Makefile setup

# RUN
docker-compose up                      # Docker run
uvicorn app.main:app --reload         # Backend only
streamlit run ui/streamlit_app.py     # Frontend only
make run-backend                       # Makefile backend

# TEST
pytest                                 # Run all tests
pytest --cov=app                       # With coverage
pytest -m unit                         # Unit tests
pytest -v tests/test_api.py           # Specific test

# QUALITY
make lint                              # Check style
make format                            # Format code
black app/                             # Format with black
flake8 app/                            # Lint with flake8

# DEBUG
curl http://localhost:8001/            # Health check
echo $ANTHROPIC_API_KEY               # Check API key
cat .env                              # View config
pip list                              # List packages

# STOP
docker-compose down                    # Stop Docker
Ctrl+C                                # Stop local servers
```

---

## ✅ Verification Checklist

After following commands, verify:

```bash
# Should return 'healthy'
curl http://localhost:8001/

# Should show Streamlit app
# Open: http://localhost:8501

# Should show API docs
# Open: http://localhost:8001/docs

# Should run successfully
pytest
```

---

## 📞 Need Help?

If a command fails:

1. **Port already in use?**
   ```bash
   lsof -ti:8001 | xargs kill -9
   ```

2. **Module not found?**
   ```bash
   pip install -r requirements.txt
   ```

3. **Virtual env not activated?**
   ```bash
   source venv/bin/activate
   ```

4. **API key missing?**
   ```bash
   cat .env | grep ANTHROPIC_API_KEY
   ```

5. **Docker issues?**
   ```bash
   docker-compose down -v && docker-compose up --build
   ```

---

**Last Updated:** 2026-06-21  
**All Commands Tested:** ✅  
**Ready to Use:** ✅
