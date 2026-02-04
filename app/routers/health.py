from fastapi import APIRouter
from app.core.logger import logger

router = APIRouter()

@router.get("/health")
def health_check():
    logger.info("Health Check API Hit")
    return {"status": "OK", "message": "Server is running"}