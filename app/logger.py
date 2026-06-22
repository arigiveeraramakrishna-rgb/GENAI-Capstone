"""Structured logging setup for the Loan Approval System.

Provides centralized logging configuration with support for both
console and file-based logging in development and production.
"""

import json
import logging
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

from app.config import settings


class JSONFormatter(logging.Formatter):
    """Custom JSON formatter for structured logging."""

    def format(self, record: logging.LogRecord) -> str:
        """Format log record as JSON.

        Args:
            record: The log record to format

        Returns:
            str: JSON-formatted log string
        """
        log_obj = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }

        if record.exc_info:
            log_obj["exception"] = self.formatException(record.exc_info)

        if hasattr(record, "request_id"):
            log_obj["request_id"] = record.request_id

        if hasattr(record, "applicant_id"):
            log_obj["applicant_id"] = record.applicant_id

        if hasattr(record, "case_id"):
            log_obj["case_id"] = record.case_id

        # Add any extra fields
        for key, value in record.__dict__.items():
            if key not in [
                "name",
                "msg",
                "args",
                "created",
                "filename",
                "funcName",
                "levelname",
                "levelno",
                "lineno",
                "module",
                "msecs",
                "message",
                "pathname",
                "process",
                "processName",
                "relativeCreated",
                "thread",
                "threadName",
                "exc_info",
                "exc_text",
                "stack_info",
                "request_id",
                "applicant_id",
                "case_id",
            ]:
                try:
                    json.dumps(value)  # Check if serializable
                    log_obj[key] = value
                except (TypeError, ValueError):
                    pass

        return json.dumps(log_obj)


class PlainFormatter(logging.Formatter):
    """Plain text formatter for development logging."""

    FORMAT = (
        "%(asctime)s - %(name)s - %(levelname)s - "
        "%(filename)s:%(lineno)d - %(message)s"
    )

    def __init__(self):
        """Initialize plain formatter."""
        super().__init__(self.FORMAT, datefmt="%Y-%m-%d %H:%M:%S")


def setup_logging(
    name: str,
    level: Optional[str] = None,
    log_file: Optional[str] = None,
) -> logging.Logger:
    """Set up logging for a module.

    Args:
        name: Logger name (usually __name__)
        level: Logging level (default: from config)
        log_file: Optional log file path

    Returns:
        logging.Logger: Configured logger instance
    """
    logger = logging.getLogger(name)

    # Avoid duplicate handlers
    if logger.handlers:
        return logger

    # Determine log level
    log_level = getattr(logging, level or settings.log_level, logging.INFO)
    logger.setLevel(log_level)

    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(log_level)

    # Choose formatter based on environment
    if settings.is_production():
        formatter = JSONFormatter()
    else:
        formatter = PlainFormatter()

    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # File handler (if specified or in production)
    if log_file or settings.is_production():
        log_path = log_file or "logs/loan-approval.log"
        Path(log_path).parent.mkdir(parents=True, exist_ok=True)

        file_handler = logging.FileHandler(log_path)
        file_handler.setLevel(log_level)
        file_handler.setFormatter(JSONFormatter())
        logger.addHandler(file_handler)

    # Prevent propagation to root logger
    logger.propagate = False

    return logger


def get_logger(name: str) -> logging.Logger:
    """Get a logger instance.

    Args:
        name: Logger name (usually __name__)

    Returns:
        logging.Logger: Logger instance
    """
    return logging.getLogger(name)


def log_loan_decision(
    logger: logging.Logger,
    applicant_id: str,
    case_id: str,
    classification: str,
    risk_score: float,
    confidence: float,
    llm_used: bool,
) -> None:
    """Log loan decision with structured fields.

    Args:
        logger: Logger instance
        applicant_id: Applicant identifier
        case_id: Unique case identifier
        classification: Decision classification
        risk_score: Calculated risk score
        confidence: Confidence level
        llm_used: Whether LLM was used
    """
    extra = {
        "applicant_id": applicant_id,
        "case_id": case_id,
        "classification": classification,
        "risk_score": risk_score,
        "confidence": confidence,
        "llm_used": llm_used,
    }

    logger.info(
        f"Loan decision: {classification} (risk={risk_score:.1f}, "
        f"confidence={confidence:.2f})",
        extra=extra,
    )


def log_agent_execution(
    logger: logging.Logger,
    agent_name: str,
    status: str,
    duration_ms: float,
    details: Optional[dict] = None,
) -> None:
    """Log agent execution with performance metrics.

    Args:
        logger: Logger instance
        agent_name: Name of the agent
        status: Execution status (success/failure)
        duration_ms: Execution time in milliseconds
        details: Optional additional details
    """
    extra = {
        "agent": agent_name,
        "status": status,
        "duration_ms": duration_ms,
    }

    if details:
        extra.update(details)

    logger.info(
        f"Agent execution: {agent_name} - {status} ({duration_ms:.0f}ms)",
        extra=extra,
    )


def log_error_with_context(
    logger: logging.Logger,
    error_msg: str,
    error: Exception,
    context: Optional[dict] = None,
) -> None:
    """Log error with context information.

    Args:
        logger: Logger instance
        error_msg: Error message
        error: Exception object
        context: Optional context dictionary
    """
    extra = {"error_type": type(error).__name__}

    if context:
        extra.update(context)

    logger.error(
        f"{error_msg}: {str(error)}",
        extra=extra,
        exc_info=True,
    )


# Application-level loggers
app_logger = setup_logging("app")
api_logger = setup_logging("api")
agent_logger = setup_logging("agent")
mcp_logger = setup_logging("mcp")
llm_logger = setup_logging("llm")
