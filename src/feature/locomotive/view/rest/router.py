from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, status

from src.feature.locomotive.dependency.controller import LocoContrDep
from src.feature.locomotive.handle import schema as loco_schema
from src.feature.locomotive.view.rest.http_exception import (
    handle_base_exceptions,
)

router = APIRouter(
    prefix="/rest/locomotives",
    tags=[
        "Locomotive",
    ],
    dependencies=[
        Depends(handle_base_exceptions),
    ],
)


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
)
async def create_one(
    loco_contr: LocoContrDep,
    loco_create_schema: loco_schema.LocoCreate,
) -> loco_schema.LocoResponse:
    return await loco_contr.create_one(loco_create_schema)


@router.post(
    "/many",
    status_code=status.HTTP_201_CREATED,
)
async def create_many(
    loco_contr: LocoContrDep,
    loco_create_schema_list: list[loco_schema.LocoCreate],
) -> list[loco_schema.LocoResponse]:
    return await loco_contr.create_many(loco_create_schema_list)


@router.get(
    "/{id}",
    status_code=status.HTTP_200_OK,
)
async def read_one_by_id(
    loco_contr: LocoContrDep,
    id: UUID,
) -> loco_schema.LocoResponse:
    return await loco_contr.read_one_by_id(id)


@router.get(
    "",
    status_code=status.HTTP_200_OK,
)
async def read_many_by_filter(
    loco_contr: LocoContrDep,
    loco_query_schema: Annotated[loco_schema.LocoQuery, Depends()],
) -> list[loco_schema.LocoResponse]:
    return await loco_contr.read_many_by_filter(loco_query_schema)


@router.put(
    "/{id}",
    status_code=status.HTTP_200_OK,
)
async def update_one_by_id(
    loco_contr: LocoContrDep,
    id: UUID,
    loco_update_schema: loco_schema.LocoUpdate,
) -> loco_schema.LocoResponse:
    return await loco_contr.update_one_by_id(id, loco_update_schema)


@router.delete(
    "/{id}",
    status_code=status.HTTP_200_OK,
)
async def delete_one_by_id(
    loco_contr: LocoContrDep,
    id: UUID,
) -> loco_schema.LocoResponse:
    return await loco_contr.delete_one_by_id(id)
