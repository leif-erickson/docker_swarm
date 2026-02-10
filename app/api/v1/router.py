from fastapi import APIRouter, Depends, HTTPException, status
from redis.asyncio import Redis
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from api.v1.deps import DBSession, RedisClient
from core.config import settings

router = APIRouter(prefix="", tags=["general"])


@router.get("/health", summary="Basic health check + dependencies")
async def health_check(
    db: DBSession,
    redis: RedisClient,
):
    """Quick check that API, PostgreSQL and Redis are responsive"""
    try:
        # Test PostgreSQL
        await db.execute(text("SELECT 1"))

        # Test Redis
        await redis.ping()

        return {
            "status": "healthy",
            "database": "ok",
            "redis": "ok",
            "environment": "production" if not settings.DEBUG else "development",
        }
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Dependency check failed: {str(exc)}",
        )


@router.get("/cache-test/{key}", summary="Simple Redis read/write demo")
async def cache_test(key: str, redis: RedisClient):
    value = await redis.get(key)
    if value:
        return {"key": key, "value": value, "source": "redis-cache"}

    # Simulate expensive operation
    new_value = f"computed-value-for-{key}"
    await redis.setex(key, 60, new_value)  # 60 seconds TTL

    return {"key": key, "value": new_value, "source": "computed"}


@router.post("/echo", summary="Simple echo endpoint (useful for testing)")
async def echo(payload: dict):
    return {
        "received": payload,
        "message": "Everything you sent came back :)",
    }


@router.get("/version", summary="Show app version / build info")
async def version():
    return {
        "project": settings.PROJECT_NAME,
        "api_version": "1.0",
        "debug": settings.DEBUG,
        "timestamp": "2026-ready",
    }