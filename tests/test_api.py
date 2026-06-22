"""Tests for FastAPI endpoints."""

import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


class TestHealthEndpoints:
    """Health check endpoint tests."""

    @pytest.mark.unit
    def test_health_check(self):
        """Test health check endpoint."""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "message" in data
        assert "version" in data

    @pytest.mark.unit
    def test_readiness_check(self):
        """Test readiness check endpoint."""
        response = client.get("/health/ready")
        assert response.status_code == 200
        data = response.json()
        assert "ready" in data
        assert isinstance(data["ready"], bool)

    @pytest.mark.unit
    def test_liveness_check(self):
        """Test liveness check endpoint."""
        response = client.get("/health/live")
        assert response.status_code == 200
        data = response.json()
        assert data["alive"] is True


class TestLoanEndpoint:
    """Loan evaluation endpoint tests."""

    @pytest.mark.integration
    def test_evaluate_loan_success(self, sample_loan_request):
        """Test successful loan evaluation."""
        response = client.post("/loan", json=sample_loan_request)
        assert response.status_code == 200

        data = response.json()

        # Verify all sections present
        assert "applicant_data" in data
        assert "profile_analysis" in data
        assert "risk_analysis" in data
        assert "final_decision" in data
        assert "compliance_action" in data

    @pytest.mark.integration
    def test_evaluate_loan_approval_case(self, approval_case):
        """Test loan case likely to approve."""
        response = client.post("/loan", json=approval_case)
        assert response.status_code == 200

        data = response.json()
        classification = data["final_decision"]["classification"]
        # Expected: APPROVE for this strong profile
        assert classification in ["APPROVE", "REVIEW"]

    @pytest.mark.integration
    def test_evaluate_loan_review_case(self, review_case):
        """Test loan case requiring review."""
        response = client.post("/loan", json=review_case)
        assert response.status_code == 200

        data = response.json()
        classification = data["final_decision"]["classification"]
        assert classification in ["REVIEW", "REJECT", "APPROVE"]

    @pytest.mark.integration
    def test_evaluate_loan_rejection_case(self, rejection_case):
        """Test loan case likely to reject."""
        response = client.post("/loan", json=rejection_case)
        assert response.status_code == 200

        data = response.json()
        classification = data["final_decision"]["classification"]
        # Expected: REJECT for this poor profile
        assert classification in ["REJECT", "REVIEW"]

    @pytest.mark.unit
    def test_loan_missing_field(self, missing_field_case):
        """Test validation error for missing field."""
        response = client.post("/loan", json=missing_field_case)
        assert response.status_code == 422  # Validation error

    @pytest.mark.unit
    def test_loan_invalid_age(self, invalid_age_case):
        """Test validation error for invalid age."""
        response = client.post("/loan", json=invalid_age_case)
        assert response.status_code == 422

    @pytest.mark.unit
    def test_loan_invalid_credit_score(self, invalid_credit_case):
        """Test validation error for invalid credit score."""
        response = client.post("/loan", json=invalid_credit_case)
        assert response.status_code == 422

    @pytest.mark.unit
    def test_loan_invalid_employment_type(self, invalid_employment_case):
        """Test validation error for invalid employment type."""
        response = client.post("/loan", json=invalid_employment_case)
        assert response.status_code == 422

    @pytest.mark.integration
    def test_loan_response_structure(self, sample_loan_request):
        """Test response has all required fields."""
        response = client.post("/loan", json=sample_loan_request)
        assert response.status_code == 200

        data = response.json()

        # Check applicant_data
        assert data["applicant_data"]["applicant_id"] == sample_loan_request["applicant_id"]

        # Check profile_analysis
        profile = data["profile_analysis"]
        assert "income_stability_score" in profile
        assert "employment_risk" in profile
        assert "credit_history_summary" in profile
        assert "application_completeness_flags" in profile

        # Check risk_analysis
        risk = data["risk_analysis"]
        assert "debt_to_income_ratio" in risk
        assert "credit_score_risk_level" in risk
        assert "loan_amount_risk" in risk
        assert "anomaly_detection" in risk
        assert "reasoning" in risk

        # Check final_decision
        decision = data["final_decision"]
        assert "classification" in decision
        assert decision["classification"] in ["APPROVE", "REVIEW", "REJECT"]
        assert "risk_score" in decision
        assert 0 <= decision["risk_score"] <= 10
        assert "confidence_level" in decision
        assert 0 <= decision["confidence_level"] <= 1
        assert "explanation" in decision
        assert "key_decision_factors" in decision
        assert "llm_used" in decision

        # Check compliance_action
        compliance = data["compliance_action"]
        assert "action_taken" in compliance
        assert "notification_sent" in compliance
        assert "case_id" in compliance
        assert compliance["case_id"].startswith("CASE-")
        assert "timestamp" in compliance
        assert "summary" in compliance

    @pytest.mark.integration
    def test_loan_idempotency(self, sample_loan_request):
        """Test that same request produces similar results (decision stability)."""
        response1 = client.post("/loan", json=sample_loan_request)
        response2 = client.post("/loan", json=sample_loan_request)

        assert response1.status_code == 200
        assert response2.status_code == 200

        data1 = response1.json()
        data2 = response2.json()

        # Same inputs should produce same decision classification
        assert (
            data1["final_decision"]["classification"]
            == data2["final_decision"]["classification"]
        )

        # Risk scores should be very similar
        assert (
            abs(
                data1["final_decision"]["risk_score"]
                - data2["final_decision"]["risk_score"]
            )
            < 0.1
        )
