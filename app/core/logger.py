import logging
import os
from logging.handlers import RotatingFileHandler
from app.core.config import LOG_LEVEL, LOG_DIR, ERROR_LOG_FILE, APP_LOG_FILE

def setup_logger():
    os.makedirs(LOG_DIR, exist_ok=True)

    logger = logging.getLogger("app_logger")
    logger.setLevel(LOG_LEVEL)

    formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] [%(name)s] %(message)s"
    )

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    
    # App log file handler
    app_file_handler = RotatingFileHandler(
        APP_LOG_FILE, maxBytes=5_000_000, backupCount=3
    )
    app_file_handler.setFormatter(formatter)

    # Error log file handler
    error_file_handler = RotatingFileHandler(
        ERROR_LOG_FILE, maxBytes=5_000_000, backupCount=33
    )
    error_file_handler.setLevel(logging.ERROR)
    error_file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(app_file_handler)
    logger.addHandler(error_file_handler)

    return logger

logger = setup_logger()
