from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.infrastructure.database.core import get_async_session

SessionDep = Annotated[AsyncSession, Depends(get_async_session)]
