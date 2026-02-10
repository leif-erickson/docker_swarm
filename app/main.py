from fastapi import FastAPI
from fastapi.responses import PlainTextResponse

from api.v1.endpoints.router import router
from core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="FastAPI + Docker Swarm boilerplate (2025/2026 edition)",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.include_router(router, prefix=settings.API_V1_STR)


@app.get("/", response_class=PlainTextResponse)
async def root():
    return "Hello from Docker Swarm ✦ FastAPI\n\n→ OpenAPI docs: /docs\n"


@app.get("/health")
async def health():
    return {"status": "ok"}