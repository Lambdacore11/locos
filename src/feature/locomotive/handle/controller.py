from uuid import UUID

from src.feature.locomotive.dependency.repository import LocoRepoDep
from src.feature.locomotive.domain import exception as loco_exc
from src.feature.locomotive.handle import schema as loco_schema


class LocoControler:
    def __init__(self, repo: LocoRepoDep) -> None:
        self._repo = repo

    async def create_one(
        self,
        loco_create_schema: loco_schema.LocoCreate,
    ) -> loco_schema.LocoResponse:
        another_loco_with_same_series = (
            await self._repo.check_one_exists_by_series(
                loco_create_schema.series
            )
        )
        if another_loco_with_same_series:
            raise loco_exc.LocoConflictSeriesError
        loco_schema_response = await self._repo.create_one(loco_create_schema)
        return loco_schema_response

    async def create_many(
        self, loco_create_schema_list: list[loco_schema.LocoCreate]
    ) -> list[loco_schema.LocoResponse]:
        loco_series_list = [loco.series for loco in loco_create_schema_list]
        loco_series_set = {loco.series for loco in loco_create_schema_list}
        if len(loco_series_list) != len(loco_series_set):
            raise loco_exc.LocoConflictSeriesError
        another_loco_with_same_series = (
            await self._repo.check_many_exists_by_series(loco_series_set)
        )
        if another_loco_with_same_series:
            raise loco_exc.LocoConflictSeriesError
        loco_response_schema_list = await self._repo.create_many(
            loco_create_schema_list
        )
        return loco_response_schema_list

    async def read_one_by_id(self, loco_id: UUID) -> loco_schema.LocoResponse:
        loco_schema_response = await self._repo.read_one_by_id(loco_id)
        if not loco_schema_response:
            raise loco_exc.LocoNotFoundError
        return loco_schema_response

    async def read_many_by_filter(
        self,
        loco_query_schema: loco_schema.LocoQuery,
    ) -> list[loco_schema.LocoResponse]:
        loco_schema_list = await self._repo.read_many_by_filter(
            loco_query_schema
        )
        return loco_schema_list

    async def update_one_by_id(
        self,
        loco_id: UUID,
        loco_update_schema: loco_schema.LocoUpdate,
    ) -> loco_schema.LocoResponse:
        loco_exists = await self._repo.check_one_exists_by_id(loco_id)
        if not loco_exists:
            raise loco_exc.LocoNotFoundError
        if loco_update_schema.series:
            loco_series = loco_update_schema.series
            another_loco_with_same_series = (
                await self._repo.check_one_exists_by_series_exclude_self(
                    loco_id, loco_series
                )
            )
            if another_loco_with_same_series:
                raise loco_exc.LocoConflictSeriesError
        loco_response_schema = await self._repo.update_by_id(
            loco_id, loco_update_schema
        )
        return loco_response_schema

    async def delete_one_by_id(
        self,
        loco_id: UUID,
    ) -> loco_schema.LocoResponse:
        loco_exists = await self._repo.check_one_exists_by_id(loco_id)
        if not loco_exists:
            raise loco_exc.LocoNotFoundError
        loco_response_schema = await self._repo.delete_by_id(loco_id)
        return loco_response_schema


async def get_loco_controller(repo: LocoRepoDep) -> LocoControler:
    return LocoControler(repo)
