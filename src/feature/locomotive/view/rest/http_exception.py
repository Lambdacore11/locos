from collections.abc import AsyncGenerator

from fastapi import HTTPException, status

from src.feature.locomotive.domain import exception as loco_base_exc

LOCO_NOT_FOUND_EXC = HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail=loco_base_exc.LocoNotFoundError.message,
)

LOCO_CONFLICT_SERIES_EXC = HTTPException(
    status_code=status.HTTP_409_CONFLICT,
    detail=loco_base_exc.LocoConflictSeriesError.message,
)


exception_map = {
    loco_base_exc.LocoNotFoundError: LOCO_NOT_FOUND_EXC,
    loco_base_exc.LocoConflictSeriesError: LOCO_CONFLICT_SERIES_EXC,
}


async def handle_base_exceptions() -> AsyncGenerator[None, None]:
    try:
        yield
    except tuple(exception_map.keys()) as exc:
        raise exception_map[type(exc)] from exc
