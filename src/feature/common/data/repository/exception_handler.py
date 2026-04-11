import logging
from collections.abc import Callable
from inspect import isfunction
from typing import Any

logger = logging.getLogger(__name__)


def method_exception_handler(meth: Callable) -> Callable:
    def wrapper(*args: Any, **kwargs: Any) -> Callable | None:
        try:
            return meth(*args, **kwargs)
        except Exception as exc:
            func_name = getattr(meth, "__name__", "unknown_method")
            logger.error(
                f"!!! Error in {func_name}: {type(exc).__name__}",
                exc_info=True,
            )

    return wrapper


def class_exception_handler[T](cls: Callable) -> Callable:
    for attr_name, attr_value in cls.__dict__.items():
        if attr_name.startswith("_"):
            continue
        if isfunction(attr_value):
            setattr(cls, attr_name, method_exception_handler(attr_value))
    return cls
