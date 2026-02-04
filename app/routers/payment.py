from fastapi import APIRouter, HTTPException
from app.services.payment_service import process_payment
from app.core.logger import logger

router = APIRouter()

@router.post("/payment")
def payment_api(amount: int):
    try:
        result = process_payment(amount)

        logger.info(f"Payment processed: {amount}")
        return amount
    except Exception:
        logger.error("Payment Failed", exc_info=True)
        raise HTTPException(status_code=500, detail="Payment failed")