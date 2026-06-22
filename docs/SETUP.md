# Environment Setup Guide

## Prerequisites

- **Python**: 3.9 or higher (recommended 3.10+)
- **Git**: For version control
- **API Key**: Anthropic API key from [console.anthropic.com](https://console.anthropic.com)
- **RAM**: Minimum 4GB (8GB recommended)
- **Disk**: 500MB free space

## Step-by-Step Setup

### Step 1: Clone or Navigate to Project

```bash
cd /home/ubuntu/Desktop/GenAI/loan-project
```

### Step 2: Create Python Virtual Environment

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**On Windows (CMD):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

### Step 3: Upgrade pip and Install Dependencies

```bash
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

**Note**: This installs all core dependencies. For development tools, run:
```bash
pip install -e ".[dev]"
```

### Step 4: Configure Environment Variables

**Copy template to .env:**
```bash
cp .env.template .env
```

**Edit .env and add your API key:**
```bash
# On macOS/Linux
nano .env

# On Windows
notepad .env
```

**Required changes in .env:**
```
ANTHROPIC_API_KEY=your-actual-api-key-here
```

**Optional configurations:**
- `ANTHROPIC_MODEL`: Change Claude model (default: claude-sonnet-4-6)
- `APP_ENV`: Set to 'production' for production
- `LOG_LEVEL`: Set to DEBUG for verbose logging
- Risk thresholds for custom decision rules

### Step 5: Verify Installation

**Check Python version:**
```bash
python --version
```

**Check dependencies installed:**
```bash
pip list | grep -E "fastapi|streamlit|langgraph|anthropic"
```

**Run quick test:**
```bash
python -c "import fastapi; import streamlit; import langgraph; print('All core dependencies installed!')"
```

---

## Running the Application

### Option 1: Run Individually (Development)

**Terminal 1 - Start FastAPI Backend:**
```bash
uvicorn app.main:app --reload --port 8001
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8001
INFO:     Application startup complete
```

**Terminal 2 - Start Streamlit UI:**
```bash
streamlit run ui/streamlit_app.py
```

You should see:
```
You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://YOUR_IP:8501
```

Access the UI at `http://localhost:8501`

### Option 2: Run Using Make (Recommended)

**Install make first** (if not already installed):
```bash
# On macOS
brew install make

# On Ubuntu/Debian
sudo apt-get install make

# On Windows with Chocolatey
choco install make
```

**Run all services:**
```bash
make install      # Install dependencies
make run-backend  # Start FastAPI
make run-frontend # Start Streamlit (in another terminal)
```

### Option 3: Run Using Docker

**Build and start containers:**
```bash
docker-compose up --build
```

This starts:
- FastAPI backend at `http://localhost:8001`
- Streamlit UI at `http://localhost:8501`

---

## Testing the Installation

### 1. Verify API is Running

```bash
curl http://localhost:8001/
```

Expected response:
```json
{
  "status": "healthy",
  "message": "Agentic AI Loan Approval System is running"
}
```

### 2. Submit a Test Loan Application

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

Expected: Detailed loan decision response

### 3. Check Streamlit UI

Navigate to `http://localhost:8501` and submit a test loan using the form.

### 4. Run Tests

```bash
pytest tests/
```

Expected: All tests pass (green checkmarks)

---

## Running Tests

### Basic Test Execution

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_api.py

# Run specific test function
pytest tests/test_api.py::test_evaluate_loan
```

### Test Coverage

```bash
# Run tests with coverage report
pytest --cov=app --cov-report=html

# Open coverage report
open htmlcov/index.html
```

### Test Categories

```bash
# Run only unit tests
pytest -m unit

# Run only integration tests
pytest -m integration

# Run only e2e tests
pytest -m e2e

# Run all except slow tests
pytest -m "not slow"
```

---

## Code Quality Checks

### Format Code

```bash
# Format with black
black app/ ui/ tests/

# Sort imports with isort
isort app/ ui/ tests/
```

### Lint Code

```bash
# Check with flake8
flake8 app/ ui/ tests/

# Check with pylint
pylint app/

# Type checking with mypy
mypy app/
```

### Run All Quality Checks

```bash
make lint  # Runs all linters
```

---

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'fastapi'"

**Solution**: Virtual environment not activated or dependencies not installed
```bash
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Issue: "ANTHROPIC_API_KEY not found"

**Solution**: `.env` file not created or API key not set
```bash
cp .env.template .env
nano .env  # Add your API key
```

### Issue: Port 8001 already in use

**Solution**: Use different port
```bash
uvicorn app.main:app --reload --port 8002
```

### Issue: Port 8501 already in use

**Solution**: Let Streamlit choose a different port
```bash
streamlit run ui/streamlit_app.py --logger.level=info
# Or manually specify port:
streamlit run ui/streamlit_app.py --server.port 8502
```

### Issue: "LLM explanation not generated"

**Possible causes:**
1. API key not set or invalid
2. Anthropic API service outage
3. Network connectivity issue

**Solution**: Check logs
```bash
# Check error logs in console
# System should fallback to rule-based explanation if API fails
```

### Issue: Tests failing with connection errors

**Solution**: Ensure FastAPI backend is running
```bash
# In separate terminal
uvicorn app.main:app --reload --port 8001
```

### Issue: "Docker not found"

**Solution**: Install Docker
- macOS: [Docker Desktop](https://www.docker.com/products/docker-desktop)
- Linux: `sudo apt-get install docker.io docker-compose`
- Windows: [Docker Desktop for Windows](https://www.docker.com/products/docker-desktop)

### Issue: Permission denied when running scripts

**Solution**: Add execute permissions
```bash
chmod +x scripts/setup.sh
./scripts/setup.sh
```

---

## Environment-Specific Setup

### Development Environment

```bash
# Install with dev dependencies
pip install -e ".[dev]"

# Set environment variables
export APP_ENV=development
export LOG_LEVEL=DEBUG
export ANTHROPIC_MODEL=claude-sonnet-4-6
```

### Production Environment

```bash
# Install only core dependencies
pip install -r requirements.txt

# Set environment variables
export APP_ENV=production
export LOG_LEVEL=WARNING
export FASTAPI_RELOAD=False
```

### Testing Environment

```bash
# Install with test dependencies
pip install -e ".[dev]"

# Set mock mode to run without API calls
export MOCK_MODE=True
export ANTHROPIC_API_KEY=dummy-key-for-testing

# Run tests
pytest
```

---

## IDE Setup

### VS Code

**Install extensions:**
- Python (Microsoft)
- Pylance
- Jupyter

**Create `.vscode/settings.json`:**
```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/venv/bin/python",
  "python.linting.enabled": true,
  "python.linting.pylintEnabled": true,
  "python.formatting.provider": "black",
  "editor.formatOnSave": true,
  "editor.rulers": [100]
}
```

**Create `.vscode/launch.json` for debugging:**
```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "FastAPI",
      "type": "python",
      "request": "launch",
      "module": "uvicorn",
      "args": ["app.main:app", "--reload", "--port", "8001"],
      "jinja": true
    }
  ]
}
```

### PyCharm

1. Open project folder
2. Go to Settings → Project → Python Interpreter
3. Add Interpreter → Existing Environment
4. Select `/path/to/venv/bin/python`
5. Run → Edit Configurations
6. Add new FastAPI configuration

---

## Useful Commands

```bash
# Activate virtual environment
source venv/bin/activate

# Deactivate virtual environment
deactivate

# Install additional package
pip install package-name

# Generate requirements.txt
pip freeze > requirements.txt

# Clear cache
find . -type d -name __pycache__ -exec rm -r {} +

# Check Python version
python --version

# List installed packages
pip list

# Check specific package version
pip show fastapi
```

---

## Docker Setup (Alternative)

### Prerequisites
- Docker installed and running

### Quick Start

```bash
# Build and start all services
docker-compose up --build

# Stop services
docker-compose down

# View logs
docker-compose logs -f
```

### Docker Commands

```bash
# Build image
docker build -t loan-approval:latest .

# Run container
docker run -p 8001:8001 \
  -e ANTHROPIC_API_KEY=your-key \
  loan-approval:latest

# Exec into running container
docker exec -it container-name bash

# View container logs
docker logs -f container-name
```

---

## Quick Reference

| Command | Purpose |
|---------|---------|
| `pip install -r requirements.txt` | Install dependencies |
| `uvicorn app.main:app --reload` | Start FastAPI |
| `streamlit run ui/streamlit_app.py` | Start UI |
| `pytest` | Run all tests |
| `pytest --cov=app` | Coverage report |
| `black app/` | Format code |
| `flake8 app/` | Lint code |
| `docker-compose up` | Start all services |
| `make install` | Install dependencies |
| `make test` | Run tests |
| `make run-all` | Start all services |

---

## Next Steps

1. ✅ Verify installation with test loan application
2. ✅ Review API documentation at `/docs` endpoint
3. ✅ Explore code architecture in `/docs/ARCHITECTURE.md`
4. ✅ Run test suite to ensure everything works
5. ✅ Review agent responsibilities in `/docs/AGENT_RESPONSIBILITIES.md`

---

**Last Updated**: 2026-06-21  
**Setup Version**: 1.0.0
