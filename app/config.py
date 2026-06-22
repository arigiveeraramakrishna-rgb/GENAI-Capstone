"""Configuration management for the Loan Approval System.

Loads configuration from environment variables with sensible defaults.
Supports development, testing, and production environments.
"""

import os
from typing import Literal

from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()


class Settings(BaseModel):
    """Application settings loaded from environment variables."""

    # Environment
    app_env: Literal["development", "production", "testing"] = Field(
        default="development", validation_alias="APP_ENV"
    )
    app_debug: bool = Field(default=True, validation_alias="APP_DEBUG")
    log_level: str = Field(default="INFO", validation_alias="LOG_LEVEL")

    # API Configuration
    port: int = Field(default=8001, validation_alias="PORT")
    host: str = Field(default="0.0.0.0", validation_alias="FASTAPI_HOST")
    api_title: str = "Agentic AI Loan Approval System"
    api_version: str = "1.0.0"

    # FastAPI
    fastapi_reload: bool = Field(default=True, validation_alias="FASTAPI_RELOAD")

    # Streamlit Configuration
    streamlit_port: int = Field(default=8501, validation_alias="STREAMLIT_SERVER_PORT")
    streamlit_headless: bool = Field(default=False, validation_alias="STREAMLIT_SERVER_HEADLESS")

    # Anthropic API
    anthropic_api_key: str = Field(default="", validation_alias="ANTHROPIC_API_KEY")
    anthropic_model: str = Field(
        default="claude-sonnet-4-6", validation_alias="ANTHROPIC_MODEL"
    )
    anthropic_base_url: str = Field(
        default="https://api.anthropic.com", validation_alias="ANTHROPIC_BASE_URL"
    )

    # Feature Flags
    enable_llm_explanations: bool = Field(default=True, validation_alias="ENABLE_LLM_EXPLANATIONS")
    enable_audit_logging: bool = Field(default=True, validation_alias="ENABLE_AUDIT_LOGGING")
    mock_mode: bool = Field(default=False, validation_alias="MOCK_MODE")

    # Risk Thresholds
    credit_score_approved: int = Field(default=750, validation_alias="CREDIT_SCORE_APPROVED")
    credit_score_reviewed: int = Field(default=650, validation_alias="CREDIT_SCORE_REVIEWED")
    credit_score_rejected: int = Field(default=600, validation_alias="CREDIT_SCORE_REJECTED")

    dti_approved: float = Field(default=0.35, validation_alias="DTI_APPROVED")
    dti_reviewed: float = Field(default=0.5, validation_alias="DTI_REVIEWED")
    dti_rejected: float = Field(default=0.6, validation_alias="DTI_REJECTED")

    loan_ratio_approved: float = Field(default=1.0, validation_alias="LOAN_RATIO_APPROVED")
    loan_ratio_reviewed: float = Field(default=1.5, validation_alias="LOAN_RATIO_REVIEWED")

    # Confidence Score Weights
    confidence_base: float = 0.5
    confidence_alignment_bonus: float = 0.15
    confidence_credit_bonus: float = 0.10
    confidence_employment_bonus: float = 0.10
    confidence_anomaly_penalty: float = 0.10
    confidence_incomplete_penalty: float = 0.15

    # Risk Score Weights
    risk_dti_weight: float = 0.40
    risk_credit_weight: float = 0.30
    risk_loan_weight: float = 0.30

    # Timeouts
    llm_timeout_seconds: int = 5
    mcp_timeout_seconds: int = 3

    # LLM Settings
    llm_temperature: float = 0.2
    llm_max_tokens: int = 300

    class Config:
        """Pydantic settings configuration."""
        populate_by_name = True
        arbitrary_types_allowed = True

    def get_llm_model(self) -> str:
        """Get the LLM model to use.

        Returns:
            str: The Claude model name
        """
        return self.anthropic_model

    def is_production(self) -> bool:
        """Check if running in production mode.

        Returns:
            bool: True if production environment
        """
        return self.app_env == "production"

    def is_development(self) -> bool:
        """Check if running in development mode.

        Returns:
            bool: True if development environment
        """
        return self.app_env == "development"

    def is_testing(self) -> bool:
        """Check if running in testing mode.

        Returns:
            bool: True if testing environment
        """
        return self.app_env == "testing"

    def should_enable_llm(self) -> bool:
        """Check if LLM explanations should be generated.

        Returns:
            bool: True if LLM should be used
        """
        if self.mock_mode:
            return False
        if not self.anthropic_api_key:
            return False
        return self.enable_llm_explanations

    def get_decision_thresholds(self) -> dict:
        """Get all decision thresholds as a dictionary.

        Returns:
            dict: Decision thresholds and limits
        """
        return {
            "credit_score": {
                "approved": self.credit_score_approved,
                "reviewed": self.credit_score_reviewed,
                "rejected": self.credit_score_rejected,
            },
            "dti": {
                "approved": self.dti_approved,
                "reviewed": self.dti_reviewed,
                "rejected": self.dti_rejected,
            },
            "loan_ratio": {
                "approved": self.loan_ratio_approved,
                "reviewed": self.loan_ratio_reviewed,
            },
        }

    def validate_api_key(self) -> bool:
        """Validate that API key is configured.

        Returns:
            bool: True if API key is present and valid
        """
        if not self.anthropic_api_key:
            return False
        return len(self.anthropic_api_key) > 10


# Global settings instance
settings = Settings()
