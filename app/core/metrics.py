from prometheus_client import Counter, generate_latest
from fastapi.responses import Response

REQUESTS = Counter('requests_total', 'Total requests')
FAILURES = Counter('failures_total', 'Total failures')

def metrics_response():
    return Response(generate_latest(), media_type="text/plain")