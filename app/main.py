"""FastAPI application for Loan Approval System.

Main API entry point with health check and loan evaluation endpoints.
Includes error handling, logging, and input validation.
"""

from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.graph import run_loan_process
from app.logger import api_logger
from app.models import LoanRequest

app = FastAPI(
    title=settings.api_title,
    version=settings.api_version,
    description="Multi-Agent Agentic AI System for Intelligent Loan Approval",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict to specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get(
    "/",
    tags=["health"],
    summary="Health Check",
    description="Verify API is running and healthy",
)
def health_check():
    """Health check endpoint.

    Returns:
        dict: Status and message
    """
    return {
        "status": "healthy",
        "message": "Agentic AI Loan Approval System is running",
        "version": settings.api_version,
        "environment": settings.app_env,
    }


@app.get(
    "/debug/config",
    tags=["debug"],
    summary="Debug Configuration",
    description="Check current configuration (for debugging)",
)
def debug_config():
    """Debug endpoint to check API configuration.

    Returns:
        dict: Current configuration values
    """
    return {
        "anthropic_api_key": "***" if settings.anthropic_api_key else "NOT SET",
        "anthropic_base_url": settings.anthropic_base_url,
        "anthropic_model": settings.anthropic_model,
        "enable_llm_explanations": settings.enable_llm_explanations,
        "mock_mode": settings.mock_mode,
        "api_key_length": len(settings.anthropic_api_key) if settings.anthropic_api_key else 0,
    }


@app.post(
    "/loan",
    tags=["loan"],
    summary="Evaluate Loan Application",
    description="Submit a loan application for analysis and receive decision",
    status_code=status.HTTP_200_OK,
)
def evaluate_loan(request: LoanRequest):
    """Process loan application through multi-agent workflow.

    Args:
        request: LoanRequest with applicant information

    Returns:
        dict: Complete LoanState with all agent outputs

    Raises:
        HTTPException: If processing fails
    """
    try:
        api_logger.info(
            f"Received loan application from {request.applicant_id}",
            extra={"applicant_id": request.applicant_id},
        )

        # Convert request to dictionary
        applicant_data = request.model_dump()

        # Execute loan processing workflow
        result = run_loan_process(applicant_data)

        api_logger.info(
            f"Loan processing completed for {request.applicant_id}",
            extra={
                "applicant_id": request.applicant_id,
                "classification": result.get(
                    "final_decision", {}
                ).get("classification"),
            },
        )

        return result

    except ValueError as e:
        api_logger.error(
            f"Validation error processing loan application: {str(e)}",
            extra={"applicant_id": request.applicant_id if request else None},
            exc_info=True,
        )
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Invalid input data: {str(e)}",
        ) from e

    except RuntimeError as e:
        api_logger.error(
            f"Runtime error processing loan application: {str(e)}",
            extra={"applicant_id": request.applicant_id if request else None},
            exc_info=True,
        )
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error processing loan application. Please try again later.",
        ) from e

    except Exception as e:
        api_logger.error(
            f"Unexpected error processing loan application: {str(e)}",
            extra={"applicant_id": request.applicant_id if request else None},
            exc_info=True,
        )
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred. Please contact support.",
        ) from e


@app.get(
    "/health/ready",
    tags=["health"],
    summary="Readiness Check",
    description="Check if API is ready to accept requests",
)
def readiness_check():
    """Readiness check for deployment orchestration.

    Returns:
        dict: Ready status and any issues
    """
    issues = []

    if not settings.validate_api_key():
        issues.append("Anthropic API key not configured")

    return {
        "ready": len(issues) == 0,
        "issues": issues,
        "timestamp": __import__("datetime").datetime.utcnow().isoformat(),
    }


@app.get(
    "/health/live",
    tags=["health"],
    summary="Liveness Check",
    description="Check if API is alive and responding",
)
def liveness_check():
    """Liveness check for deployment orchestration.

    Returns:
        dict: Alive status
    """
    return {
        "alive": True,
        "timestamp": __import__("datetime").datetime.utcnow().isoformat(),
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        app,
        host=settings.host,
        port=settings.port,
        reload=settings.fastapi_reload,
    )