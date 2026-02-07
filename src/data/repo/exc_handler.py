import asyncio
import logging
from collections.abc import Callable
from functools import wraps
from typing import Any

from sqlalchemy.exc import SQLAlchemyError

logger = logging.getLogger(__name__)


def db_error_handler(func: Callable) -> Callable:
    @wraps(func)
    async def wrapper(*args: Any, **kwargs: Any) -> Any:  # noqa: ANN401
        try:
            return await func(*args, **kwargs)
        except SQLAlchemyError as e:
            func_name = getattr(func, "__name__", "unknown_function")
            logger.error(
                f"🔥Database error in {func_name}: {type(e).__name__}",
                exc_info=True,
                extra={"function": func_name},
            )
            raise

    return wrapper


def repo_error_handler[T](cls: type[T]) -> type[T]:
    for attr_name, attr_value in cls.__dict__.items():
        if attr_name.startswith("_"):
            continue

        if callable(attr_value) and asyncio.iscoroutinefunction(attr_value):
            setattr(cls, attr_name, db_error_handler(attr_value))

    return cls
