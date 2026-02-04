import time
import psutil
from app.core.logger import logger


def log_system_health():
    cpu = psutil.cpu_percent()
    memory = psutil.virtual_memory().percent

    logger.info(
        f"System health | CPU Usage: {cpu}% | Memory Usage: {memory}%"
    )