import random
import time
from app.core.logger import logger
from app.core.config import RETRY_ATTEMPTS

def call_external():
    logger.info({"event": "external_call"})

    if random.random() < 0.5:
        logger.error({"event": "external_failure"})
        raise Exception("fail")

    return {"payment": "approved"}

def call_external_with_retry():
    for i in range(RETRY_ATTEMPTS):
        try:
            return call_external()
        except Exception:
            time.sleep(2 ** i)

    raise Exception("failed after retries")