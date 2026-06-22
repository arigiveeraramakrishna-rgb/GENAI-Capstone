"""Tests for MCP server implementations."""

import pytest

from app.mcp_servers.applicant_db import get_applicant_context
from app.mcp_servers.decision_synthesis import synthesize_decision
from app.mcp_servers.notification_system import send_notification
from app.mcp_servers.risk_rules_db import get_risk_rules


class TestApplicantDBServer:
    """Tests for ApplicantDB MCP server."""

    @pytest.mark.unit
    def test_get_applicant_context(self):
        """Test applicant context retrieval."""
        context = get_applicant_context(
            applicant_id="TEST001",
            age=35,
            income=75000,
            employment_type="Salaried",
            liabilities=50000,
        )

        assert "income_stability_score" in context
        assert 0 <= context["income_stability_score"] <= 10
        assert "employment_risk" in context
        assert context["employment_risk"] in ["Low", "Medium", "High"]
        assert "credit_history_summary" in context
        assert "application_completeness_flags" in context
        assert isinstance(context["application_completeness_flags"], list)

    @pytest.mark.unit
    def test_salaried_employment_low_risk(self):
        """Test salaried employment has low risk."""
        context = get_applicant_context(
            applicant_id="TEST001",
            age=35,
            income=75000,
            employment_type="Salaried",
            liabilities=50000,
        )

        assert context["employment_risk"] == "Low"

    @pytest.mark.unit
    def test_self_employed_higher_risk(self):
        """Test self-employed has higher risk."""
        context = get_applicant_context(
            applicant_id="TEST001",
            age=35,
            income=75000,
            employment_type="Self-Employed",
            liabilities=50000,
        )

        assert context["employment_risk"] in ["Medium", "High"]


class TestRiskRulesServer:
    """Tests for RiskRulesDB MCP server."""

    @pytest.mark.unit
    def test_get_risk_rules(self):
        """Test risk rules retrieval."""
        rules = get_risk_rules()

        assert "credit_score_thresholds" in rules
        assert "dti_limits" in rules
        assert "loan_ratio_limits" in rules

    @pytest.mark.unit
    def test_risk_rules_structure(self):
        """Test risk rules have expected structure."""
        rules = get_risk_rules()

        # Credit score thresholds
        assert "approved" in rules["credit_score_thresholds"]
        assert "reviewed" in rules["credit_score_thresholds"]
        assert "rejected" in rules["credit_score_thresholds"]

        # DTI limits
        assert "approved" in rules["dti_limits"]
        assert "reviewed" in rules["dti_limits"]
        assert "rejected" in rules["dti_limits"]

        # Loan ratio limits
        assert "approved" in rules["loan_ratio_limits"]
        assert "reviewed" in rules["loan_ratio_limits"]


class TestDecisionSynthesis:
    """Tests for DecisionSynthesis MCP server."""

    @pytest.mark.unit
    def test_synthesize_decision_approve(self):
        """Test approval decision synthesis."""
        decision = synthesize_decision(
            credit_score=780,
            debt_to_income_ratio=0.32,
            loan_amount_risk="Low",
            anomaly_detection=False,
        )

        assert decision["classification"] in ["APPROVE", "REVIEW"]
        assert isinstance(decision["risk_score"], (int, float))

    @pytest.mark.unit
    def test_synthesize_decision_review(self):
        """Test review decision synthesis."""
        decision = synthesize_decision(
            credit_score=700,
            debt_to_income_ratio=0.45,
            loan_amount_risk="High",
            anomaly_detection=False,
        )

        assert decision["classification"] in ["REVIEW", "REJECT"]

    @pytest.mark.unit
    def test_synthesize_decision_reject(self):
        """Test rejection decision synthesis."""
        decision = synthesize_decision(
            credit_score=520,
            debt_to_income_ratio=0.70,
            loan_amount_risk="High",
            anomaly_detection=True,
        )

        assert decision["classification"] == "REJECT"

    @pytest.mark.unit
    def test_decision_output_structure(self):
        """Test decision output has required fields."""
        decision = synthesize_decision(
            credit_score=720,
            debt_to_income_ratio=0.42,
            loan_amount_risk="Medium",
            anomaly_detection=False,
        )

        assert "classification" in decision
        assert "risk_score" in decision


class TestNotificationSystem:
    """Tests for NotificationSystem MCP server."""

    @pytest.mark.unit
    def test_send_notification(self):
        """Test notification sending."""
        result = send_notification(
            applicant_id="TEST001",
            classification="APPROVE",
            risk_score=2.5,
        )

        assert "case_id" in result
        assert result["case_id"].startswith("CASE-")
        assert "timestamp" in result
        assert "notification_sent" in result
        assert result["notification_sent"] is True

    @pytest.mark.unit
    def test_notification_case_id_format(self):
        """Test case ID format."""
        result = send_notification(
            applicant_id="TEST001",
            classification="REVIEW",
            risk_score=5.5,
        )

        case_id = result["case_id"]
        # Format: CASE-YYYY-XXXXX
        parts = case_id.split("-")
        assert len(parts) == 3
        assert parts[0] == "CASE"
        assert len(parts[1]) == 4  # Year
        assert len(parts[2]) == 6  # Sequence

    @pytest.mark.unit
    def test_notification_timestamp_iso_format(self):
        """Test timestamp is in ISO format."""
        result = send_notification(
            applicant_id="TEST001",
            classification="REJECT",
            risk_score=8.5,
        )

        timestamp = result["timestamp"]
        # Should contain T for ISO format
        assert "T" in timestamp
        assert "Z" in timestamp
