from typing import Annotated

from fastapi import Depends
from sqlalchemy import delete, insert, select, update

from ...constant.enum import LocoOrderEnum, LocoTypeEnum
from ...infra.database import SessionDep
from ..model.locomotive import Locomotive
from .exc_handler import repo_error_handler


@repo_error_handler
class LocoRepo:
    def __init__(self, session: SessionDep) -> None:
        self.session = session

    async def create_one(self, loco_data: dict) -> Locomotive:
        result = await self.session.execute(
            insert(Locomotive).values(**loco_data).returning(Locomotive)
        )
        await self.session.commit()
        return result.scalar_one()

    async def create_many(self, locos_data: list[dict]) -> list[Locomotive]:
        result = await self.session.execute(
            insert(Locomotive).values(locos_data).returning(Locomotive)
        )
        await self.session.commit()
        return list(result.scalars())

    async def get_one_by_series(
        self,
        loco_series: str,
    ) -> Locomotive | None:
        result = await self.session.execute(
            select(Locomotive).where(Locomotive.series == loco_series)
        )
        return result.scalar_one_or_none()

    async def get_many_by_filter(
        self,
        limit: int | None = None,
        offset: int | None = None,
        order_by: LocoOrderEnum | None = None,
        loco_introduced_year: int | None = None,
        loco_retired_year: int | None = None,
        loco_nickname: str | None = None,
        loco_type: LocoTypeEnum | None = None,
        loco_axle: str | None = None,
        loco_speed: int | None = None,
        loco_power: int | None = None,
        loco_weight: int | None = None,
        loco_factory: str | None = None,
    ) -> list[Locomotive]:
        stmt = select(Locomotive)

        if loco_introduced_year:
            stmt = stmt.where(
                Locomotive.introduced_year == loco_introduced_year
            )
        if loco_retired_year:
            stmt = stmt.where(Locomotive.retired_year == loco_retired_year)
        if loco_nickname:
            stmt = stmt.where(Locomotive.nickname == loco_nickname)
        if loco_type:
            stmt = stmt.where(Locomotive.type == loco_type)
        if loco_axle:
            stmt = stmt.where(Locomotive.axle == loco_axle)
        if loco_speed:
            stmt = stmt.where(Locomotive.speed == loco_speed)
        if loco_power:
            stmt = stmt.where(Locomotive.power == loco_power)
        if loco_weight:
            stmt = stmt.where(Locomotive.weight == loco_weight)
        if loco_factory:
            stmt = stmt.where(Locomotive.factories.contains([loco_factory]))

        if order_by == LocoOrderEnum.IY:
            stmt = stmt.order_by(Locomotive.introduced_year)
        elif order_by == LocoOrderEnum.RY:
            stmt = stmt.order_by(Locomotive.retired_year)
        elif order_by == LocoOrderEnum.NN:
            stmt = stmt.order_by(Locomotive.nickname)
        elif order_by == LocoOrderEnum.TY:
            stmt = stmt.order_by(Locomotive.type)
        elif order_by == LocoOrderEnum.AX:
            stmt = stmt.order_by(Locomotive.axle)
        elif order_by == LocoOrderEnum.SP:
            stmt = stmt.order_by(Locomotive.speed)
        elif order_by == LocoOrderEnum.PO:
            stmt = stmt.order_by(Locomotive.power)
        elif order_by == LocoOrderEnum.WE:
            stmt = stmt.order_by(Locomotive.weight)
        elif order_by == LocoOrderEnum.FA:
            stmt = stmt.order_by(Locomotive.factories)
        else:
            stmt = stmt.order_by(Locomotive.series)

        if limit:
            stmt = stmt.limit(limit)
        if offset:
            stmt = stmt.offset(offset)

        result = await self.session.execute(stmt)
        return list(result.scalars())

    async def update_by_series(
        self,
        loco_series: str,
        loco_data: dict,
    ) -> Locomotive:
        update_result = await self.session.execute(
            update(Locomotive)
            .values(**loco_data)
            .where(Locomotive.series == loco_series)
            .returning(Locomotive)
        )
        await self.session.commit()
        return update_result.scalar_one()

    async def delete_by_series(self, loco_series: str) -> Locomotive:
        result = await self.session.execute(
            delete(Locomotive)
            .where(Locomotive.series == loco_series)
            .returning(Locomotive)
        )
        await self.session.commit()
        return result.scalar_one()

    async def check_exists_by_series(self, loco_series: str) -> bool:
        result = await self.session.execute(
            select(Locomotive).where(Locomotive.series == loco_series)
        )
        return result.scalar_one_or_none() is not None


async def get_loco_repo(session: SessionDep) -> LocoRepo:
    return LocoRepo(session)


LocoRepoDep = Annotated[LocoRepo, Depends(get_loco_repo)]
