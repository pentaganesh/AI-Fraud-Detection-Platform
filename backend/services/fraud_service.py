from backend.models.transaction import (
    FraudScreeningResponse,
    TransactionRequest,
)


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