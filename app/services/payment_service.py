from app.services.external_api import call_external_with_retry
from app.core.logger import logger
import time

def process_payment():
    start = time.time()

    result = call_external_with_retry()

    duration = time.time() - start

    logger.info({
        "event": "payment_processed",
        "duration": duration,
        "status": "success"
    })

    return {"status": "success", "data": result}