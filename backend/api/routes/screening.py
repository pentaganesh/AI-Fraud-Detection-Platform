from fastapi import APIRouter

from backend.models.transaction import (
    FraudScreeningResponse,
    TransactionRequest,
)
from backend.services.fraud_service import screen_transaction

router = APIRouter(
    prefix="/screen",
    tags=["Fraud Screening"],
)


@router.post("", response_model=FraudScreeningResponse)
def screen(
    transaction: TransactionRequest,
) -> FraudScreeningResponse:
    return screen_transaction(transaction)