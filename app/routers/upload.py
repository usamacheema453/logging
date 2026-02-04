from fastapi import APIRouter, UploadFile, File
from app.services.upload_service import save_file
from app.core.logger import logger

router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    logger.info(f"upload request recevied: {file.filename}")

    result = save_file(file)

    logger.info(f"uploaded completed: {file.filename}")
    return {
        "status": "success",
        "file": result
    }