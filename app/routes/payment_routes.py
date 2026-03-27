from fastapi import APIRouter
from app.services.payment_service import process_payment
from app.core.metrics import REQUESTS, FAILURES, metrics_response

router = APIRouter()

@router.get("/health")
def health():
    return {"status": "ok"}

@router.get("/process")
def process():
    REQUESTS.inc()
    try:
        return process_payment()
    except Exception:
        FAILURES.inc()
        return {"status": "error", "message": "payment failed"}

@router.get("/metrics")
def metrics():
    return metrics_response()