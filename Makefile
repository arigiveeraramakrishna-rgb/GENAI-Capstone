.PHONY: help install install-dev test test-cov lint format clean run-backend run-frontend run-all docker-build docker-up docker-down

help:
	@echo "Agentic AI Loan Approval System - Development Commands"
	@echo ""
	@echo "Setup & Installation:"
	@echo "  make install           Install core dependencies"
	@echo "  make install-dev       Install with development tools"
	@echo ""
	@echo "Testing & Quality:"
	@echo "  make test              Run all tests"
	@echo "  make test-cov          Run tests with coverage report"
	@echo "  make lint              Run all linters (flake8, black, isort)"
	@echo "  make format            Format code with black and isort"
	@echo ""
	@echo "Running Applications:"
	@echo "  make run-backend       Start FastAPI server (port 8001)"
	@echo "  make run-frontend      Start Streamlit UI (port 8501)"
	@echo "  make run-all           Start both backend and frontend"
	@echo ""
	@echo "Maintenance:"
	@echo "  make clean             Clean cache and build artifacts"
	@echo "  make requirements      Update requirements.txt"

install:
	@echo "Installing dependencies..."
	pip install --upgrade pip setuptools wheel
	pip install -r requirements.txt
	@echo "Installation complete!"

install-dev:
	@echo "Installing with development dependencies..."
	pip install --upgrade pip setuptools wheel
	pip install -e ".[dev]"
	@echo "Development installation complete!"

test:
	@echo "Running tests..."
	pytest -v
	@echo "Tests complete!"

test-cov:
	@echo "Running tests with coverage..."
	pytest --cov=app --cov-report=html --cov-report=term-missing
	@echo "Coverage report generated in htmlcov/index.html"

lint:
	@echo "Running linters..."
	@echo "Checking with flake8..."
	flake8 app/ ui/ tests/ --max-line-length=100 --exclude venv,__pycache__
	@echo "Checking imports with isort..."
	isort --check-only app/ ui/ tests/
	@echo "Checking format with black..."
	black --check app/ ui/ tests/
	@echo "Linting complete!"

format:
	@echo "Formatting code..."
	black app/ ui/ tests/
	isort app/ ui/ tests/
	@echo "Formatting complete!"

clean:
	@echo "Cleaning cache and build artifacts..."
	find . -type d -name __pycache__ -exec rm -r {} + 2>/dev/null || true
	find . -type d -name .pytest_cache -exec rm -r {} + 2>/dev/null || true
	find . -type d -name htmlcov -exec rm -r {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
	find . -type d -name ".mypy_cache" -exec rm -r {} + 2>/dev/null || true
	rm -rf dist/ build/ *.egg-info
	@echo "Clean complete!"

run-backend:
	@echo "Starting FastAPI backend on http://localhost:8001"
	@echo "API docs available at http://localhost:8001/docs"
	uvicorn app.main:app --reload --port 8001

run-frontend:
	@echo "Starting Streamlit frontend on http://localhost:8501"
	streamlit run ui/streamlit_app.py

run-all:
	@echo "To run both services, open two terminals:"
	@echo "Terminal 1: make run-backend"
	@echo "Terminal 2: make run-frontend"


requirements:
	@echo "Updating requirements.txt..."
	pip freeze > requirements.txt
	@echo "requirements.txt updated!"

.DEFAULT_GOAL := help
