from pydantic import BaseModel, Field


class TransactionRequest(BaseModel):
    transaction_id: str = Field(..., min_length=1)
    amount: float = Field(..., gt=0)
    country: str = Field(..., min_length=2)
    is_international: bool = False


class FraudScreeningResponse(BaseModel):
    transaction_id: str
    risk_score: float
    decision: str
    reasons: list[str]