from collections.abc import AsyncGenerator
from unittest.mock import AsyncMock, MagicMock

import pytest
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.pool import StaticPool

from ..constant.enum import LocoTypeEnum
from ..data.model.base import Base

TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"


@pytest.fixture
async def test_engine() -> AsyncGenerator[AsyncEngine, None]:
    engine = create_async_engine(
        TEST_DATABASE_URL,
        echo=False,
        future=True,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield engine

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

    await engine.dispose()


@pytest.fixture
async def test_session(
    test_engine: AsyncEngine,
) -> AsyncGenerator[AsyncSession, None]:
    async_session = async_sessionmaker(
        test_engine,
        class_=AsyncSession,
        expire_on_commit=False,
        autoflush=False,
    )

    async with async_session() as session:
        yield session


@pytest.fixture
def mock_session() -> MagicMock:
    session = MagicMock(spec=AsyncSession)
    session.execute = AsyncMock()
    session.commit = AsyncMock()
    mock_result = MagicMock()
    mock_scalars = MagicMock()
    mock_result.scalar_one = MagicMock()
    mock_result.scalar_one_or_none = MagicMock()
    mock_result.scalars = MagicMock(return_value=mock_scalars)
    session.execute.return_value = mock_result
    return session


@pytest.fixture
async def sample_loco_a() -> dict:
    return {
        "series": "А",  # noqa: RUF001
        "introduced": 1832,
        "retired": 1930,
        "nickname": None,
        "type": LocoTypeEnum.P,
        "axle": "2-3-0",
        "speed": 90,
        "power": 800,
        "weight": 65,
        "factories": [
            "Коломенский",
        ],
    }


@pytest.fixture
async def sample_loco_b() -> dict:
    return {
        "series": "Д",
        "introduced": 1864,
        "retired": 1920,
        "nickname": "Двухпарка",
        "type": LocoTypeEnum.P,
        "axle": "2-2-0",
        "speed": 90,
        "power": 500,
        "weight": 48,
        "factories": [
            "Коломенский",
            "Cail (Франция)",
        ],
    }


@pytest.fixture(scope="function")
async def sample_loco_c() -> dict:
    return {
        "series": "Ч",
        "introduced": 1881,
        "retired": 1930,
        "nickname": "Чекуша",
        "type": LocoTypeEnum.F,
        "axle": "0-4-0",
        "speed": 55,
        "power": 700,
        "weight": 53,
        "factories": [
            "Коломенский",
        ],
    }
