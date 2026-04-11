from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from src.infrastructure.database.environment import db_settings

async_engine = create_async_engine(
    url=db_settings.url,
    echo=True,
    isolation_level="REPEATABLE READ",
    pool_size=10,
    max_overflow=20,
    pool_recycle=3600,
)


async_session_factory = async_sessionmaker(
    bind=async_engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
)


async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_factory() as session:
        yield session
