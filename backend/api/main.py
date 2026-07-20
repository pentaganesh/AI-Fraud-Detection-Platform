from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="AI Fraud Detection Platform",
    description="Production-grade AI platform for fraud detection and investigation",
    version="0.1.0",
)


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


@app.get("/")
def root() -> dict[str, str]:
    return {
        "message": "Welcome to the AI Fraud Detection Platform!",
        "status": "running",
        "version": "0.1.0",
    }


@app.get("/health")
def health_check() -> dict[str, str]:
    return {
        "status": "healthy",
        "service": "fraud-detection-api",
        "version": "0.1.0",
    }


@app.post("/screen", response_model=FraudScreeningResponse)
def screen_transaction(
    transaction: TransactionRequest,
) -> FraudScreeningResponse:
    risk_score = 0.1
    reasons: list[str] = []

    if transaction.amount >= 5000:
        risk_score += 0.5
        reasons.append("High transaction amount")

    if transaction.is_international:
        risk_score += 0.3
        reasons.append("International transaction")

    risk_score = round(min(risk_score, 1.0), 2)
    decision = "review" if risk_score >= 0.5 else "approve"

    return FraudScreeningResponse(
        transaction_id=transaction.transaction_id,
        risk_score=risk_score,
        decision=decision,
        reasons=reasons,
    )
