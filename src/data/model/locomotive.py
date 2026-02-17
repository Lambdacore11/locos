from sqlalchemy import CheckConstraint, Integer, String
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import Mapped, mapped_column

from ...constant.enum import LocoTypeEnum
from .base import Base


class Locomotive(Base):
    __tablename__ = "locomotives"

    series: Mapped[str] = mapped_column(
        String(1),
        CheckConstraint(
            "series ~ '^[А-ЯЁѲV]$'",  # noqa: RUF001
            name="ck_locomotives_series_format",
        ),
        primary_key=True,
    )
    introduced_year: Mapped[int] = mapped_column(
        Integer,
        CheckConstraint(
            "introduced_year >= 1837 AND introduced_year <= 1917",
            name="ck_locomotives_introduced_year_range",
        ),
        index=True,
    )
    retired_year: Mapped[int] = mapped_column(
        Integer,
        CheckConstraint(
            "retired_year >= 1837 AND retired_year <= 1985",
            name="ck_locomotives_retired_year_range",
        ),
        index=True,
    )
    nickname: Mapped[str | None] = mapped_column(
        String(50),
        CheckConstraint(
            "nickname IS NULL OR nickname ~ '^[А-ЯЁ][а-яё]+$'",  # noqa: RUF001
            name="ck_locomotives_nickname_format",
        ),
    )
    type: Mapped[LocoTypeEnum]
    axle: Mapped[str] = mapped_column(
        String(5),
        CheckConstraint(
            "axle ~ '^[0-9]-[0-9]-[0-9]$'", name="ck_locomotives_axle_format"
        ),
        index=True,
    )
    speed: Mapped[int] = mapped_column(
        Integer,
        CheckConstraint(
            "speed > 0 AND speed < 200", name="ck_locomotives_speed_range"
        ),
        index=True,
    )
    power: Mapped[int] = mapped_column(
        Integer,
        CheckConstraint(
            "power > 0 AND power < 2000", name="ck_locomotives_power_range"
        ),
        index=True,
    )
    weight: Mapped[int] = mapped_column(
        Integer,
        CheckConstraint(
            "weight > 0 AND weight < 200", name="ck_locomotives_weight_range"
        ),
        index=True,
    )
    factories: Mapped[list[str]] = mapped_column(
        ARRAY(String(100)), index=True
    )
    images_url: Mapped[list[str] | None] = mapped_column(
        ARRAY(String(500)), index=True
    )

    # Also name the table-level constraint
    __table_args__ = (
        CheckConstraint(
            "retired_year >= introduced_year",
            name="ck_locomotives_years_order",
        ),
    )

    def __repr__(self) -> str:
        return (
            f"Locomotive(series={self.series!r}, "
            f"years={self.introduced_year}-{self.retired_year}, "
            f"nickname={self.nickname!r})"
        )
