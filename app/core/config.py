import os

APP_NAME= "FASTAPI Logging System"
LOG_LEVEL= os.getenv("LOG_LEVEL", "INFO")

LOG_DIR="logs"
APP_LOG_FILE=f"{LOG_DIR}/app.log"
ERROR_LOG_FILE=f"{LOG_DIR}/error.log"

UPLOAD_DIR="uploads"
IMAGE_DIR=f"{UPLOAD_DIR}/images"
PDF_DIR=f"{UPLOAD_DIR}/pdfs"
MAX_FILE_SIZE=5 * 1024 * 1024 
