from fastapi import APIRouter, HTTPException
from app.services.user_services import create_user
from app.core.logger import logger

router = APIRouter()

@router.post("/users")
def create_user_api(name: str, email: str):
    try:
        user = create_user(name, email)
        logger.info(f"User Created: {email}")
        return user
    except Exception as e:
        logger.error("User created failed", exc_info=True)
        raise HTTPException(status_code=500, detail="User Created Failed")