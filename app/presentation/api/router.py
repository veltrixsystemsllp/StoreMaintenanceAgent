from fastapi import APIRouter

from app.presentation.api import health, stores, tickets

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(stores.router)
api_router.include_router(tickets.router)
