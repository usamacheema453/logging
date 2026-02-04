import os
import shutil
from fastapi import UploadFile, HTTPException
from app.core.logger import logger
from app.core.config import IMAGE_DIR, PDF_DIR, MAX_FILE_SIZE

ALLOWED_IMAGES_TYPES = ["image/png", "image/jpeg", "image/jpg"]
ALLOWED_PDF_TYPES = ["application/pdf"]

def ensure_dirs():
    os.makedirs(IMAGE_DIR, exist_ok=True)
    os.makedirs(PDF_DIR, exist_ok=True)

def validate_file(file: UploadFile):
    logger.debug(f"Validating file: {file.filename} | {file.content_type}")

    if not file.content_type:
        logger.warning("file content type missing")
        raise HTTPException(status_code=400, detail="Invalid file type")
    
    if (
        file.content_type not in ALLOWED_IMAGES_TYPES and file.content_type not in ALLOWED_PDF_TYPES
    ):
        logger.warning(f"blocked file type: {file.content_type}")
        raise HTTPException(status_code=400, detail="Only images or pdfs allowed")
    
def save_file(file: UploadFile):
    ensure_dirs()
    validate_file(file)
    destination_dir = IMAGE_DIR
    file_type = "image"

    if file.content_type in ALLOWED_IMAGES_TYPES:
        destination_dir = PDF_DIR
        file_type = "pdf"
    file_path=os.path.join(destination_dir, file.filename)
    
    logger.info(f"Saving {file_type} file to {file_path}")

    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        logger.info(f"File saved successfully: {file.filename}")

        return {
            "filename": file.filename,
            "type": file_type,
            "path": file_path
        }
    except Exception as e:
        logger.error("File save failed", exc_info=True)
        raise HTTPException(status_code=500, detail="File upload failed")