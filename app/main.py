from fastapi import FastAPI
from app.routes.payment_routes import router

app = FastAPI(title="Resilient Payment API")

app.include_router(router)