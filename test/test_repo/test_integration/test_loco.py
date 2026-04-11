import pytest
from sqlalchemy import insert, select
from sqlalchemy.exc import NoResultFound
from sqlalchemy.ext.asyncio import AsyncSession

from src.feature.locomotive.data.model import Locomotive
from src.feature.locomotive.data.repository import LocoRepo
from src.feature.locomotive.domain.enum import LocoOrderEnum, LocoTypeEnum


class TestInegrationLocoRepo:
    @pytest.fixture(autouse=True)
    def _setup(
        self,
        test_session: AsyncSession,
        sample_loco_a: dict,
        sample_loco_b: dict,
        sample_loco_c: dict,
    ) -> None:
        self.session = test_session
        self.repo = LocoRepo(test_session)
        self.loco_a = sample_loco_a
        self.loco_b = sample_loco_b
        self.loco_c = sample_loco_c
        self.locos = [sample_loco_a, sample_loco_b, sample_loco_c]

    async def _create_data(self) -> None:
        await self.session.execute(insert(Locomotive).values(self.locos))

    async def test_create_one(self) -> None:
        created = await self.repo.create_one(self.loco_a)
        saved = (
            await self.session.execute(
                select(Locomotive).where(
                    Locomotive.series == self.loco_a["series"]
                )
            )
        ).scalar_one()

        assert created
        assert saved
        assert created.series == saved.series == self.loco_a["series"]
        assert (
            created.introduced_year
            == saved.introduced_year
            == self.loco_a["introduced_year"]
        )
        assert (
            created.retired_year
            == saved.retired_year
            == self.loco_a["retired_year"]
        )
        assert created.nickname == saved.nickname == self.loco_a["nickname"]
        assert created.type == saved.type == self.loco_a["type"]
        assert created.axle == saved.axle == self.loco_a["axle"]
        assert created.speed == saved.speed == self.loco_a["speed"]
        assert created.power == saved.power == self.loco_a["power"]
        assert created.weight == saved.weight == self.loco_a["weight"]
        assert created.factories == saved.factories == self.loco_a["factories"]
        assert created.images_url == saved.images_url

    async def test_create_many(self) -> None:
        created = await self.repo.create_many(self.locos)
        saved = (
            (await self.session.execute(select(Locomotive))).scalars().all()
        )

        assert created
        assert saved
        assert len(self.locos) == len(created) == len(saved)

    async def test_read_one_by_series(self) -> None:
        await self._create_data()
        found = await self.repo.read_one_by_series(self.loco_a["series"])
        not_found = await self.repo.read_one_by_series("NONEXISTENT")

        assert found
        assert found.series == self.loco_a["series"]
        assert found.introduced_year == self.loco_a["introduced_year"]
        assert found.retired_year == self.loco_a["retired_year"]
        assert found.nickname == self.loco_a["nickname"]
        assert found.type == self.loco_a["type"]
        assert found.axle == self.loco_a["axle"]
        assert found.speed == self.loco_a["speed"]
        assert found.power == self.loco_a["power"]
        assert found.weight == self.loco_a["weight"]
        assert found.factories == self.loco_a["factories"]

        assert not not_found

    async def test_get_many_by_filter(self) -> None:
        await self._create_data()
        result = await self.repo.read_many_by_filter()

        assert result
        assert len(result) == len(self.locos)

    async def test_update_by_series(self) -> None:
        await self._create_data()

        update_data = {k: v for k, v in self.loco_b.items() if k != "series"}
        updated = await self.repo.update_by_series(
            self.loco_a["series"], update_data
        )
        saved = (
            await self.session.execute(
                select(Locomotive).where(
                    Locomotive.series == self.loco_a["series"]
                )
            )
        ).scalar_one()

        assert updated
        assert saved
        assert updated.series == saved.series == self.loco_a["series"]
        assert (
            updated.introduced_year
            == saved.introduced_year
            == update_data["introduced_year"]
        )
        assert (
            updated.retired_year
            == saved.retired_year
            == update_data["retired_year"]
        )
        assert updated.nickname == saved.nickname == update_data["nickname"]
        assert updated.type == saved.type == update_data["type"]
        assert updated.axle == saved.axle == update_data["axle"]
        assert updated.speed == saved.speed == update_data["speed"]
        assert updated.power == saved.power == update_data["power"]
        assert updated.weight == saved.weight == update_data["weight"]
        assert updated.factories == saved.factories == update_data["factories"]
        assert updated.images_url == saved.images_url

    async def test_delete_by_series(self) -> None:
        await self._create_data()

        result = await self.repo.delete_by_series(self.loco_a["series"])

        assert result
        assert result
        assert result.series == self.loco_a["series"]
        assert result.introduced_year == self.loco_a["introduced_year"]
        assert result.retired_year == self.loco_a["retired_year"]
        assert result.nickname == self.loco_a["nickname"]
        assert result.type == self.loco_a["type"]
        assert result.axle == self.loco_a["axle"]
        assert result.speed == self.loco_a["speed"]
        assert result.power == self.loco_a["power"]
        assert result.weight == self.loco_a["weight"]
        assert result.factories == self.loco_a["factories"]

        with pytest.raises(NoResultFound):
            await self.repo.delete_by_series(self.loco_a["series"])

    async def test_check_exists_by_series(self) -> None:
        await self._create_data()

        found = await self.repo.check_exists_by_series(self.loco_a["series"])
        not_found = await self.repo.check_exists_by_series("nonexistent")

        assert found
        assert not not_found

    async def test_filter_by_introduced_year(self) -> None:
        await self._create_data()

        results = await self.repo.read_many_by_filter(
            loco_introduced_year=self.loco_a["introduced_year"]
        )

        assert len(results) == 1
        assert results[0].series == self.loco_a["series"]
        assert results[0].introduced_year == self.loco_a["introduced_year"]

        results = await self.repo.read_many_by_filter(
            loco_introduced_year=9999
        )
        assert len(results) == 0

    async def test_filter_by_retired_year(self) -> None:
        await self._create_data()

        results = await self.repo.read_many_by_filter(
            loco_retired_year=self.loco_b["retired_year"]
        )

        assert len(results) >= 1
        assert all(
            loco.retired_year == self.loco_b["retired_year"]
            for loco in results
        )

    async def test_filter_by_nickname(self) -> None:
        await self._create_data()

        if self.loco_a["nickname"]:
            results = await self.repo.read_many_by_filter(
                loco_nickname=self.loco_a["nickname"]
            )

            assert len(results) >= 1
            assert all(
                loco.nickname == self.loco_a["nickname"] for loco in results
            )

        results = await self.repo.read_many_by_filter(
            loco_nickname="GhostTrain"
        )
        assert len(results) == 0

    async def test_filter_by_type(self) -> None:
        await self._create_data()

        passenger_results = await self.repo.read_many_by_filter(
            loco_type=LocoTypeEnum.P
        )

        if passenger_results:
            assert all(
                loco.type == LocoTypeEnum.P for loco in passenger_results
            )

        freight_results = await self.repo.read_many_by_filter(
            loco_type=LocoTypeEnum.F
        )

        if freight_results:
            assert all(loco.type == LocoTypeEnum.F for loco in freight_results)

    async def test_filter_by_axle(self) -> None:
        await self._create_data()

        results = await self.repo.read_many_by_filter(
            loco_axle=self.loco_a["axle"]
        )

        assert len(results) >= 1
        assert all(loco.axle == self.loco_a["axle"] for loco in results)

    async def test_filter_by_speed(self) -> None:
        await self._create_data()

        results = await self.repo.read_many_by_filter(
            loco_speed=self.loco_a["speed"]
        )

        assert len(results) >= 1
        assert all(loco.speed == self.loco_a["speed"] for loco in results)

    async def test_filter_by_power(self) -> None:
        await self._create_data()

        results = await self.repo.read_many_by_filter(
            loco_power=self.loco_a["power"]
        )

        assert len(results) >= 1
        assert all(loco.power == self.loco_a["power"] for loco in results)

    async def test_filter_by_weight(self) -> None:
        await self._create_data()

        results = await self.repo.read_many_by_filter(
            loco_weight=self.loco_a["weight"]
        )

        assert len(results) >= 1
        assert all(loco.weight == self.loco_a["weight"] for loco in results)

    async def test_filter_by_factory(self) -> None:
        await self._create_data()

        if self.loco_a["factories"]:
            factory_to_find = self.loco_a["factories"][0]
            results = await self.repo.read_many_by_filter(
                loco_factory=factory_to_find
            )

            assert len(results) >= 1
            assert all(factory_to_find in loco.factories for loco in results)

        results = await self.repo.read_many_by_filter(
            loco_factory="NonExistentFactory"
        )
        assert len(results) == 0

    async def test_filter_combinations(self) -> None:
        await self._create_data()

        results = await self.repo.read_many_by_filter(
            loco_type=self.loco_a["type"], loco_speed=self.loco_a["speed"]
        )

        for loco in results:
            assert loco.type == self.loco_a["type"]
            assert loco.speed == self.loco_a["speed"]

    async def test_order_by_series_default(self) -> None:
        await self._create_data()

        results = await self.repo.read_many_by_filter()

        series_list = [loco.series for loco in results]
        assert series_list == sorted(series_list)

    async def test_order_by_introduced_year(self) -> None:
        await self._create_data()

        results = await self.repo.read_many_by_filter(
            order_by=LocoOrderEnum.IY
        )

        years = [loco.introduced_year for loco in results]
        assert years == sorted(years)

    async def test_order_by_retired_year(self) -> None:
        await self._create_data()

        results = await self.repo.read_many_by_filter(
            order_by=LocoOrderEnum.RY
        )

        years = [loco.retired_year for loco in results]
        assert years == sorted(years)

    async def test_order_by_nickname(self) -> None:
        await self._create_data()

        results = await self.repo.read_many_by_filter(
            order_by=LocoOrderEnum.NN
        )

        nicknames = [loco.nickname for loco in results if loco.nickname]
        assert nicknames == sorted(nicknames)

    async def test_order_by_type(self) -> None:
        await self._create_data()

        results = await self.repo.read_many_by_filter(
            order_by=LocoOrderEnum.TY
        )

        types = [loco.type.value for loco in results]
        assert types == sorted(types)

    async def test_order_by_axle(self) -> None:
        await self._create_data()

        results = await self.repo.read_many_by_filter(
            order_by=LocoOrderEnum.AX
        )

        axles = [loco.axle for loco in results]
        assert axles == sorted(axles)

    async def test_order_by_speed(self) -> None:
        await self._create_data()

        results = await self.repo.read_many_by_filter(
            order_by=LocoOrderEnum.SP
        )

        speeds = [loco.speed for loco in results]
        assert speeds == sorted(speeds)

    async def test_order_by_power(self) -> None:
        await self._create_data()

        results = await self.repo.read_many_by_filter(
            order_by=LocoOrderEnum.PO
        )

        powers = [loco.power for loco in results]
        assert powers == sorted(powers)

    async def test_order_by_weight(self) -> None:
        await self._create_data()

        results = await self.repo.read_many_by_filter(
            order_by=LocoOrderEnum.WE
        )

        weights = [loco.weight for loco in results]
        assert weights == sorted(weights)

    async def test_order_by_factories(self) -> None:
        await self._create_data()

        results = await self.repo.read_many_by_filter(
            order_by=LocoOrderEnum.FA
        )

        factories = []
        for loco in results:
            if loco.factories:
                factories.append(loco.factories[0])
            else:
                factories.append("")

        assert factories == sorted(factories)

    async def test_limit(self) -> None:
        await self._create_data()

        all_results = await self.repo.read_many_by_filter()

        limit = 2
        limited_results = await self.repo.read_many_by_filter(limit=limit)

        assert len(limited_results) == min(limit, len(all_results))

    async def test_offset(self) -> None:
        await self._create_data()

        all_results = await self.repo.read_many_by_filter()

        offset_results = await self.repo.read_many_by_filter(offset=1)

        if len(all_results) > 1:
            assert len(offset_results) == len(all_results) - 1
            assert offset_results[0].series == all_results[1].series

    async def test_limit_and_offset(self) -> None:
        await self._create_data()

        all_results = await self.repo.read_many_by_filter()

        if len(all_results) >= 3:
            results = await self.repo.read_many_by_filter(limit=1, offset=1)
            assert len(results) == 1
            assert results[0].series == all_results[1].series

    async def test_empty_result_filters(self) -> None:
        await self._create_data()

        results = await self.repo.read_many_by_filter(
            loco_type=LocoTypeEnum.P,
            loco_speed=999,
            loco_factory="NonExistent",
        )

        assert len(results) == 0

    @pytest.mark.parametrize(
        "order_enum",
        [
            LocoOrderEnum.SE,
            LocoOrderEnum.IY,
            LocoOrderEnum.RY,
            LocoOrderEnum.NN,
            LocoOrderEnum.TY,
            LocoOrderEnum.AX,
            LocoOrderEnum.SP,
            LocoOrderEnum.PO,
            LocoOrderEnum.WE,
            LocoOrderEnum.FA,
            None,
        ],
    )
    async def test_all_orderings_return_results(
        self,
        order_enum: LocoOrderEnum,
    ) -> None:
        await self._create_data()

        results = await self.repo.read_many_by_filter(order_by=order_enum)

        assert len(results) == len(self.locos)

    async def test_filter_with_ordering(self) -> None:
        await self._create_data()

        results = await self.repo.read_many_by_filter(
            loco_type=LocoTypeEnum.P, order_by=LocoOrderEnum.SP
        )

        assert all(loco.type == LocoTypeEnum.P for loco in results)

        speeds = [loco.speed for loco in results]
        assert speeds == sorted(speeds)
