from fastapi import FastAPI
from app.api.v1.router import api_router

app = FastAPI(
    title="Aegis ContextOS API",
    openapi_url="/api/v1/openapi.json"
)

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "Welcome to Aegis ContextOS Backend!"}
