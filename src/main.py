from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from infrastructure.database.core import async_engine
from src.feature.common.data.model.base import Base
from src.insert_db_data import insert_data


async def init_db() -> None:
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncGenerator:
    await init_db()
    await insert_data()
    yield


app = FastAPI(
    title="Паровозы Российской Империи API",
    description="База данных паровозов по сериям",
    version="1.0",
    lifespan=lifespan,
)
