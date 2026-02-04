from fastapi import FastAPI
from app.middleware.request_logger import log_request
from app.core.monitoring import log_system_health
from app.routers import health, user, payment, upload

app = FastAPI(title="Logging and Monitoring System")

app.middleware("http")(log_request)

app.include_router(health.router, prefix="/api")
app.include_router(user.router, prefix="/api")
app.include_router(payment.router, prefix="/api")
app.include_router(upload.router, prefix="/api")
