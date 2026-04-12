from uuid import UUID

from sqlalchemy import delete, insert, select, update

from src.feature.locomotive.data.model import Locomotive
from src.feature.locomotive.domain.enum import LocoOrderEnum
from src.feature.locomotive.handle import schema as loco_schema
from src.infrastructure.database.dependency import SessionDep


class LocoRepo:
    def __init__(self, session: SessionDep) -> None:
        self._session = session

    async def create_one(
        self,
        loco_create_schema: loco_schema.LocoCreate,
    ) -> loco_schema.LocoResponse:
        loco_dict = loco_create_schema.model_dump()
        stmt_result = await self._session.execute(
            insert(Locomotive).values(**loco_dict).returning(Locomotive)
        )
        await self._session.commit()
        loco_model = stmt_result.scalar_one()
        loco_response_schema = loco_schema.LocoResponse.model_validate(
            loco_model
        )
        return loco_response_schema

    async def create_many(
        self,
        loco_create_schema_list: list[loco_schema.LocoCreate],
    ) -> list[loco_schema.LocoResponse]:
        loco_dict_list = [
            loco.model_dump() for loco in loco_create_schema_list
        ]
        stmt_result = await self._session.execute(
            insert(Locomotive).values(loco_dict_list).returning(Locomotive)
        )
        await self._session.commit()
        loco_model_seq = stmt_result.scalars().all()
        loco_schema_response_list = [
            loco_schema.LocoResponse.model_validate(loco)
            for loco in loco_model_seq
        ]
        return loco_schema_response_list

    async def read_one_by_id(
        self,
        loco_id: UUID,
    ) -> loco_schema.LocoResponse | None:
        stmt_result = await self._session.execute(
            select(Locomotive).where(Locomotive.id == loco_id)
        )
        loco_model = stmt_result.scalar_one_or_none()
        if loco_model:
            loco_response_schema = loco_schema.LocoResponse.model_validate(
                loco_model
            )
            return loco_response_schema
        return None

    async def read_many_by_filter(
        self,
        loco_query_schema: loco_schema.LocoQuery,
    ) -> list[loco_schema.LocoResponse]:
        stmt = select(Locomotive)

        if loco_query_schema.introduced_year:
            stmt = stmt.where(
                Locomotive.introduced_year == loco_query_schema.introduced_year
            )
        if loco_query_schema.retired_year:
            stmt = stmt.where(
                Locomotive.retired_year == loco_query_schema.retired_year
            )
        if loco_query_schema.nickname:
            stmt = stmt.where(
                Locomotive.nickname == loco_query_schema.nickname
            )
        if loco_query_schema.type:
            stmt = stmt.where(Locomotive.type == loco_query_schema.type)
        if loco_query_schema.axle:
            stmt = stmt.where(Locomotive.axle == loco_query_schema.axle)
        if loco_query_schema.speed:
            stmt = stmt.where(Locomotive.speed == loco_query_schema.speed)
        if loco_query_schema.power:
            stmt = stmt.where(Locomotive.power == loco_query_schema.power)
        if loco_query_schema.weight:
            stmt = stmt.where(Locomotive.weight == loco_query_schema.weight)
        if loco_query_schema.factory:
            stmt = stmt.where(
                Locomotive.factories.contains([loco_query_schema.factory])
            )

        if loco_query_schema.order_by == LocoOrderEnum.IY:
            stmt = stmt.order_by(Locomotive.introduced_year)
        elif loco_query_schema.order_by == LocoOrderEnum.RY:
            stmt = stmt.order_by(Locomotive.retired_year)
        elif loco_query_schema.order_by == LocoOrderEnum.NN:
            stmt = stmt.order_by(Locomotive.nickname)
        elif loco_query_schema.order_by == LocoOrderEnum.TY:
            stmt = stmt.order_by(Locomotive.type)
        elif loco_query_schema.order_by == LocoOrderEnum.AX:
            stmt = stmt.order_by(Locomotive.axle)
        elif loco_query_schema.order_by == LocoOrderEnum.SP:
            stmt = stmt.order_by(Locomotive.speed)
        elif loco_query_schema.order_by == LocoOrderEnum.PO:
            stmt = stmt.order_by(Locomotive.power)
        elif loco_query_schema.order_by == LocoOrderEnum.WE:
            stmt = stmt.order_by(Locomotive.weight)
        elif loco_query_schema.order_by == LocoOrderEnum.FA:
            stmt = stmt.order_by(Locomotive.factories)
        else:
            stmt = stmt.order_by(Locomotive.series)

        if loco_query_schema.limit:
            stmt = stmt.limit(loco_query_schema.limit)
        if loco_query_schema.offset:
            stmt = stmt.offset(loco_query_schema.offset)

        stmt_result = await self._session.execute(stmt)
        loco_model_seq = stmt_result.scalars().all()
        loco_response_schema_list = [
            loco_schema.LocoResponse.model_validate(loco)
            for loco in loco_model_seq
        ]
        return loco_response_schema_list

    async def update_by_id(
        self,
        loco_id: UUID,
        loco_update_schema: loco_schema.LocoUpdate,
    ) -> loco_schema.LocoResponse:
        loco_dict = loco_update_schema.model_dump()
        stmt_result = await self._session.execute(
            update(Locomotive)
            .values(**loco_dict)
            .where(Locomotive.id == loco_id)
            .returning(Locomotive)
        )
        await self._session.commit()
        loco_model = stmt_result.scalar_one()
        loco_response_schema = loco_schema.LocoResponse.model_validate(
            loco_model
        )
        return loco_response_schema

    async def delete_by_id(
        self,
        loco_id: UUID,
    ) -> loco_schema.LocoResponse:
        stmt_result = await self._session.execute(
            delete(Locomotive)
            .where(Locomotive.id == loco_id)
            .returning(Locomotive)
        )
        await self._session.commit()
        loco_model = stmt_result.scalar_one()
        loco_response_schema = loco_schema.LocoResponse.model_validate(
            loco_model
        )
        return loco_response_schema

    async def check_one_exists_by_id(self, loco_id: UUID) -> bool:
        stmt_result = await self._session.execute(
            select(Locomotive).where(Locomotive.id == loco_id)
        )
        loco_model = stmt_result.scalar_one_or_none()
        return loco_model is not None

    async def check_one_exists_by_series(self, loco_series: str) -> bool:
        stmt_result = await self._session.execute(
            select(Locomotive).where(Locomotive.series == loco_series)
        )
        loco_model = stmt_result.scalar_one_or_none()
        return loco_model is not None

    async def check_many_exists_by_series(
        self,
        loco_series_set: set[str],
    ) -> bool:
        stmt_result = await self._session.execute(
            select(Locomotive.series)
            .where(Locomotive.series.in_(loco_series_set))
            .limit(1)
        )
        loco_model = stmt_result.scalar()
        return loco_model is not None

    async def check_one_exists_by_series_exclude_self(
        self,
        loco_id: UUID,
        loco_series: str,
    ) -> bool:
        stmt_result = await self._session.execute(
            select(Locomotive)
            .where(Locomotive.id != loco_id)
            .where(Locomotive.series == loco_series)
        )
        loco_model = stmt_result.scalar_one_or_none()
        return loco_model is not None


async def get_loco_repo(session: SessionDep) -> LocoRepo:
    return LocoRepo(session)
