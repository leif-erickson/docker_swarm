from typing import Annotated, Generator

from fastapi import Depends, HTTPException, status
from redis.asyncio import Redis, from_url
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from core.config import settings

# ─── Database ────────────────────────────────────────────────────────────────

engine = create_async_engine(settings.DATABASE_URL, echo=settings.DEBUG)
async_session = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


async def get_db() -> Generator[AsyncSession, None, None]:
    async with async_session() as session:
        yield session


DBSession = Annotated[AsyncSession, Depends(get_db)]


# ─── Redis ───────────────────────────────────────────────────────────────────

async def get_redis() -> Generator[Redis, None, None]:
    redis = from_url(settings.REDIS_URL, decode_responses=True)
    try:
        yield redis
    finally:
        await redis.aclose()


RedisClient = Annotated[Redis, Depends(get_redis)]