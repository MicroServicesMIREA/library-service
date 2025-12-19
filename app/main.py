from fastapi import FastAPI, Response
from .database import engine
from . import models
from .routers import library
from .middleware import MetricsMiddleware
from .metrics import get_metrics
from .logging_config import setup_logging
import logging

# Настройка логирования
setup_logging()
logger = logging.getLogger(__name__)

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Library Service",
    description="Микросервис для управления личной библиотекой",
    version="1.0.0"
)

# Добавляем middleware для сбора метрик
app.add_middleware(MetricsMiddleware)

app.include_router(library.router, prefix="/api/v1/library", tags=["library"])

@app.get("/")
def read_root():
    return {"message": "Library Service is running!"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "library"}

@app.get("/metrics")
def metrics():
    return Response(content=get_metrics(), media_type="text/plain")