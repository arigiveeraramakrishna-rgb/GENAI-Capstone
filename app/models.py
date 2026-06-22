from pydantic import BaseModel

class LoanRequest(BaseModel):
    applicant_id: str
    age: int
    income: float
    employment_type: str
    credit_score: int
    loan_amount: float
    tenure: int
    liabilities: float
    location: str
    application_timestamp: str