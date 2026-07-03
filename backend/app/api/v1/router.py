from fastapi import APIRouter

from app.api.v1 import auth, projects, drift, supply_chain, alerts, consortium

api_router = APIRouter()
api_router.include_router(auth.router, tags=["auth"], prefix="/auth")
api_router.include_router(projects.router, tags=["projects"], prefix="/projects")
api_router.include_router(drift.router, tags=["drift"], prefix="/drift")
api_router.include_router(supply_chain.router, tags=["supply-chain"], prefix="/supply-chain")
api_router.include_router(alerts.router, tags=["alerts"], prefix="/alerts")
api_router.include_router(consortium.router, tags=["consortium"], prefix="/consortium")
