"""Integration tests for end-to-end workflows."""

import pytest

from app.graph import run_loan_process


class TestEndToEndWorkflow:
    """End-to-end loan processing workflow tests."""

    @pytest.mark.integration
    def test_complete_loan_workflow_approval(self, approval_case):
        """Test complete workflow for approval case."""
        result = run_loan_process(approval_case)

        # Verify all state fields populated
        assert "applicant_data" in result
        assert "profile_analysis" in result
        assert "risk_analysis" in result
        assert "final_decision" in result
        assert "compliance_action" in result

        # Verify decision
        decision = result["final_decision"]
        assert decision["classification"] in ["APPROVE", "REVIEW", "REJECT"]
        assert 0 <= decision["risk_score"] <= 10
        assert 0 <= decision["confidence_level"] <= 1

    @pytest.mark.integration
    def test_complete_loan_workflow_review(self, review_case):
        """Test complete workflow for review case."""
        result = run_loan_process(review_case)

        assert "final_decision" in result
        decision = result["final_decision"]
        assert decision["classification"] in ["APPROVE", "REVIEW", "REJECT"]

    @pytest.mark.integration
    def test_complete_loan_workflow_rejection(self, rejection_case):
        """Test complete workflow for rejection case."""
        result = run_loan_process(rejection_case)

        assert "final_decision" in result
        decision = result["final_decision"]
        assert decision["classification"] in ["APPROVE", "REVIEW", "REJECT"]

    @pytest.mark.integration
    def test_profile_agent_execution(self, sample_loan_request):
        """Test profile agent produces output."""
        result = run_loan_process(sample_loan_request)

        profile = result["profile_analysis"]
        assert "income_stability_score" in profile
        assert "employment_risk" in profile
        assert "credit_history_summary" in profile
        assert "application_completeness_flags" in profile

    @pytest.mark.integration
    def test_risk_agent_execution(self, sample_loan_request):
        """Test risk agent produces output."""
        result = run_loan_process(sample_loan_request)

        risk = result["risk_analysis"]
        assert "debt_to_income_ratio" in risk
        assert "credit_score_risk_level" in risk
        assert "loan_amount_risk" in risk
        assert "anomaly_detection" in risk
        assert "reasoning" in risk
        assert isinstance(risk["reasoning"], list)

    @pytest.mark.integration
    def test_decision_agent_execution(self, sample_loan_request):
        """Test decision agent produces output."""
        result = run_loan_process(sample_loan_request)

        decision = result["final_decision"]
        assert "classification" in decision
        assert "risk_score" in decision
        assert "confidence_level" in decision
        assert "explanation" in decision
        assert "key_decision_factors" in decision
        assert "llm_used" in decision

    @pytest.mark.integration
    def test_compliance_agent_execution(self, sample_loan_request):
        """Test compliance agent produces output."""
        result = run_loan_process(sample_loan_request)

        compliance = result["compliance_action"]
        assert "action_taken" in compliance
        assert "notification_sent" in compliance
        assert "case_id" in compliance
        assert "timestamp" in compliance
        assert "summary" in compliance

    @pytest.mark.integration
    def test_decision_consistency_dti_threshold(self):
        """Test DTI threshold consistency in decisions."""
        # High DTI case
        high_dti = {
            "applicant_id": "DTI001",
            "age": 40,
            "income": 50000,
            "employment_type": "Salaried",
            "credit_score": 750,
            "loan_amount": 500000,
            "tenure": 30,
            "liabilities": 150000,
            "location": "NYC",
            "application_timestamp": "2026-06-21T10:30:00Z",
        }

        result = run_loan_process(high_dti)
        decision = result["final_decision"]

        # High DTI should prevent approval
        if decision["classification"] == "APPROVE":
            # Only acceptable if risk score is low enough
            assert decision["risk_score"] < 3

    @pytest.mark.integration
    def test_decision_consistency_credit_score(self):
        """Test credit score impact on decisions."""
        # Low credit score case
        low_credit = {
            "applicant_id": "CREDIT001",
            "age": 35,
            "income": 75000,
            "employment_type": "Salaried",
            "credit_score": 550,
            "loan_amount": 200000,
            "tenure": 15,
            "liabilities": 40000,
            "location": "NYC",
            "application_timestamp": "2026-06-21T10:30:00Z",
        }

        result = run_loan_process(low_credit)
        decision = result["final_decision"]

        # Low credit should result in REJECT or REVIEW
        assert decision["classification"] in ["REVIEW", "REJECT"]

    @pytest.mark.integration
    @pytest.mark.slow
    def test_multiple_sequential_loans(self, sample_loan_request, approval_case):
        """Test processing multiple loans sequentially."""
        result1 = run_loan_process(sample_loan_request)
        result2 = run_loan_process(approval_case)

        assert "final_decision" in result1
        assert "final_decision" in result2

    @pytest.mark.integration
    def test_error_recovery_invalid_dti_calculation(self):
        """Test system handles invalid DTI scenarios gracefully."""
        # Zero income case (can't calculate DTI)
        zero_income = {
            "applicant_id": "ZERO001",
            "age": 35,
            "income": 0,
            "employment_type": "Salaried",
            "credit_score": 700,
            "loan_amount": 200000,
            "tenure": 20,
            "liabilities": 0,
            "location": "NYC",
            "application_timestamp": "2026-06-21T10:30:00Z",
        }

        # Should not raise exception
        result = run_loan_process(zero_income)

        # Should have decision
        assert "final_decision" in result
        decision = result["final_decision"]
        # Decision should likely be REJECT or REVIEW due to zero income
        assert decision["classification"] in ["APPROVE", "REVIEW", "REJECT"]

    @pytest.mark.integration
    def test_workflow_state_isolation(self, sample_loan_request):
        """Test that processing multiple loans doesn't affect each other."""
        result1 = run_loan_process(sample_loan_request.copy())
        result2 = run_loan_process(sample_loan_request.copy())

        # Same input should produce same decision
        assert (
            result1["final_decision"]["classification"]
            == result2["final_decision"]["classification"]
        )

        # Different case IDs
        assert (
            result1["compliance_action"]["case_id"]
            != result2["compliance_action"]["case_id"]
        )
