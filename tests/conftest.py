"""Pytest configuration and shared fixtures for test suite."""

import json
from datetime import datetime
from typing import Any, Dict

import pytest


@pytest.fixture
def sample_loan_request() -> Dict[str, Any]:
    """Sample valid loan application request.

    Returns:
        dict: Valid LoanRequest data
    """
    return {
        "applicant_id": "TEST001",
        "age": 35,
        "income": 75000,
        "employment_type": "Salaried",
        "credit_score": 720,
        "loan_amount": 300000,
        "tenure": 20,
        "liabilities": 50000,
        "location": "NYC",
        "application_timestamp": "2026-06-21T10:30:00Z",
    }


@pytest.fixture
def approval_case() -> Dict[str, Any]:
    """Loan case likely to be approved.

    Returns:
        dict: LoanRequest data for approval case
    """
    return {
        "applicant_id": "APPROVE001",
        "age": 45,
        "income": 120000,
        "employment_type": "Salaried",
        "credit_score": 780,
        "loan_amount": 300000,
        "tenure": 25,
        "liabilities": 20000,
        "location": "SF",
        "application_timestamp": datetime.utcnow().isoformat() + "Z",
    }


@pytest.fixture
def review_case() -> Dict[str, Any]:
    """Loan case likely to require review.

    Returns:
        dict: LoanRequest data for review case
    """
    return {
        "applicant_id": "REVIEW001",
        "age": 28,
        "income": 50000,
        "employment_type": "Self-Employed",
        "credit_score": 680,
        "loan_amount": 400000,
        "tenure": 30,
        "liabilities": 80000,
        "location": "LA",
        "application_timestamp": datetime.utcnow().isoformat() + "Z",
    }


@pytest.fixture
def rejection_case() -> Dict[str, Any]:
    """Loan case likely to be rejected.

    Returns:
        dict: LoanRequest data for rejection case
    """
    return {
        "applicant_id": "REJECT001",
        "age": 55,
        "income": 40000,
        "employment_type": "Unemployed",
        "credit_score": 520,
        "loan_amount": 500000,
        "tenure": 35,
        "liabilities": 150000,
        "location": "Chicago",
        "application_timestamp": datetime.utcnow().isoformat() + "Z",
    }


@pytest.fixture
def invalid_age_case(sample_loan_request) -> Dict[str, Any]:
    """Invalid case: age out of range.

    Args:
        sample_loan_request: Sample request fixture

    Returns:
        dict: Invalid request
    """
    invalid = sample_loan_request.copy()
    invalid["age"] = 150
    return invalid


@pytest.fixture
def invalid_credit_case(sample_loan_request) -> Dict[str, Any]:
    """Invalid case: credit score out of range.

    Args:
        sample_loan_request: Sample request fixture

    Returns:
        dict: Invalid request
    """
    invalid = sample_loan_request.copy()
    invalid["credit_score"] = 900
    return invalid


@pytest.fixture
def invalid_employment_case(sample_loan_request) -> Dict[str, Any]:
    """Invalid case: invalid employment type.

    Args:
        sample_loan_request: Sample request fixture

    Returns:
        dict: Invalid request
    """
    invalid = sample_loan_request.copy()
    invalid["employment_type"] = "InvalidType"
    return invalid


@pytest.fixture
def missing_field_case(sample_loan_request) -> Dict[str, Any]:
    """Invalid case: missing required field.

    Args:
        sample_loan_request: Sample request fixture

    Returns:
        dict: Invalid request
    """
    invalid = sample_loan_request.copy()
    del invalid["income"]
    return invalid


# Pytest markers
def pytest_configure(config):
    """Configure custom pytest markers.

    Args:
        config: Pytest config object
    """
    config.addinivalue_line(
        "markers", "unit: Unit tests for individual components"
    )
    config.addinivalue_line(
        "markers", "integration: Integration tests for multi-component workflows"
    )
    config.addinivalue_line("markers", "e2e: End-to-end tests")
    config.addinivalue_line("markers", "slow: Slow running tests")
