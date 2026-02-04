from app.core.logger import logger

def process_payment(amount: int):
    logger.debug(f"Processing amount: {amount}")

    if amount <= 0:
        logger.warning("Invalid payment amount")
        raise Exception("Invalid Amount")
    
    return {
        "amount": amount,
        "status": "success"
    }