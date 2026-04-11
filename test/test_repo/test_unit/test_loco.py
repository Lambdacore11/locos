from typing import Any
from unittest.mock import MagicMock

import pytest

from src.feature.locomotive.data.repository import LocoRepo


class TestUnitLocoRepo:
    @pytest.fixture(autouse=True)
    def _setup(
        self,
        mock_session: MagicMock,
        sample_loco_a: dict,
        sample_loco_b: dict,
        sample_loco_c: dict,
    ) -> None:
        self.session = mock_session
        self.repo = LocoRepo(mock_session)
        self.loco_a = sample_loco_a
        self.loco_b = sample_loco_b
        self.loco_c = sample_loco_c

    def _create_mock_result(
        self,
        return_value: Any,
        method_name: str,
    ) -> MagicMock:
        mock_result = MagicMock()
        if "." in method_name:
            methods = method_name.split(".")
            current = mock_result

            for method in methods[:-1]:
                current = getattr(current, method).return_value

                if current is None:
                    current = MagicMock()
                    getattr(current, method).return_value = current

            getattr(current, methods[-1]).return_value = return_value

        else:
            getattr(mock_result, method_name).return_value = return_value

        return mock_result

    def _setup_mock_execute(
        self,
        return_value: Any,
        method_name: str,
    ) -> None:
        mock_result = self._create_mock_result(return_value, method_name)
        self.session.execute.return_value = mock_result

    async def test_create_one(self) -> None:
        expected = self.loco_a
        self._setup_mock_execute(expected, "scalar_one")
        result = await self.repo.create_one(expected)
        self.session.execute.assert_called_once()
        self.session.commit.assert_called_once()
        assert result == expected

    async def test_create_many(self) -> None:
        expected = [self.loco_a, self.loco_b, self.loco_c]
        self._setup_mock_execute(expected, "scalars.all")
        result = await self.repo.create_many(expected)
        self.session.execute.assert_called_once()
        self.session.commit.assert_called_once()
        assert result == expected

    async def test_read_one_by_series(self) -> None:
        expected = self.loco_a
        self._setup_mock_execute(expected, "scalar_one_or_none")
        result = await self.repo.read_one_by_series(expected["series"])
        self.session.execute.assert_called_once()
        assert result == expected

    async def test_read_many_by_filter(self) -> None:
        expected = [self.loco_a, self.loco_b, self.loco_c]
        self._setup_mock_execute(expected, "scalars.all")
        result = await self.repo.read_many_by_filter()
        self.session.execute.assert_called_once()
        assert expected == result

    async def test_update_by_series(self) -> None:
        expected = self.loco_a
        self._setup_mock_execute(expected, "scalar_one")
        result = await self.repo.update_by_series(
            self.loco_a["series"], self.loco_a
        )
        self.session.execute.assert_called_once()
        self.session.commit.assert_called_once()
        assert expected == result

    async def test_delete_by_series(self) -> None:
        expected = self.loco_a
        self._setup_mock_execute(expected, "scalar_one")
        result = await self.repo.delete_by_series(self.loco_a["series"])
        self.session.execute.assert_called_once()
        self.session.commit.assert_called_once()
        assert expected == result

    async def test_check_exists_by_series(self) -> None:
        expected = True
        self._setup_mock_execute(expected, "scalar_one")
        result = await self.repo.check_exists_by_series(self.loco_a["series"])
        self.session.execute.assert_called_once()
        assert expected == result
