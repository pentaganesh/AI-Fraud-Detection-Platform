from fastapi import APIRouter, status

from backend.models.transaction import (
    FraudScreeningResponse,
    TransactionRequest,
)
# UPDATED: Import the existing request and response models.

from backend.services.fraud_service import (
    screen_transaction as screen_transaction_service,
)
# UPDATED: Import the existing fraud-screening function.
# The alias prevents a naming conflict with the API route function below.


router = APIRouter(
    tags=["Fraud Screening"],
)


@router.post(
    "/screen",
    response_model=FraudScreeningResponse,
    status_code=status.HTTP_200_OK,
    summary="Screen a financial transaction",
    description=(
        "Evaluate a financial transaction using rule-based fraud checks "
        "and return the transaction risk score, decision, and reasons."
    ),
)
def screen_transaction(
    request: TransactionRequest,
) -> FraudScreeningResponse:
    """
    Screen a financial transaction and return its fraud-risk assessment.

    FastAPI validates the incoming JSON against TransactionRequest before
    passing the validated request to the fraud service.
    """

    return screen_transaction_service(request)
    # UPDATED: Call the existing function from fraud_service.py.