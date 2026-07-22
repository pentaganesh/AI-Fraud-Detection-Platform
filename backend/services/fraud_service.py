from backend.core.logging import get_logger
from backend.models.transaction import (
    FraudScreeningResponse,
    TransactionRequest,
)

logger = get_logger(__name__)


def screen_transaction(
    transaction: TransactionRequest,
) -> FraudScreeningResponse:
    risk_score = 0.1
    triggered_rules: list[str] = []

    if transaction.amount >= 5000:
        risk_score += 0.5
        triggered_rules.append("high_amount")

    if transaction.is_international:
        risk_score += 0.3
        triggered_rules.append("international_transaction")

    risk_score = round(min(risk_score, 1.0), 2)

    decision = "review" if risk_score >= 0.5 else "approve"

    logger.info(
        "fraud_screening_completed",
        extra={
            "transaction_id": transaction.transaction_id,
            "risk_score": risk_score,
            "decision": decision,
            "triggered_rules": triggered_rules,
        },
    )

    return FraudScreeningResponse(
    transaction_id=transaction.transaction_id,
    risk_score=risk_score,
    decision=decision,
    reasons=triggered_rules,

    )