from uuid import UUID, uuid4

from sqlalchemy import CheckConstraint, Integer, String, Uuid
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import Mapped, mapped_column

from src.feature.common.data.model.base import Base
from src.feature.locomotive.domain import (
    constraint as loco_fld_csr,
)
from src.feature.locomotive.domain import enum as loco_enum


class Locomotive(Base):
    __tablename__ = "locomotives"

    id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid4,
    )
    series: Mapped[str] = mapped_column(
        String(length=loco_fld_csr.SERIES.max_len), unique=True
    )
    introduced_year: Mapped[int] = mapped_column(Integer, index=True)
    retired_year: Mapped[int] = mapped_column(Integer, index=True)
    nickname: Mapped[str | None] = mapped_column(
        String(length=loco_fld_csr.NICKNAME.max_len)
    )
    type: Mapped[loco_enum.LocoTypeEnum]
    axle: Mapped[str] = mapped_column(
        String(length=loco_fld_csr.AXLE.max_len),
        index=True,
    )
    speed: Mapped[int] = mapped_column(Integer, index=True)
    power: Mapped[int] = mapped_column(Integer, index=True)
    weight: Mapped[int] = mapped_column(Integer, index=True)
    factories: Mapped[list[str]] = mapped_column(
        ARRAY(String(loco_fld_csr.FACTORY.max_len)), index=True
    )
    images_url: Mapped[list[str] | None] = mapped_column(
        ARRAY(String(loco_fld_csr.IMAGE_URL.max_len)), index=True
    )

    __table_args__ = (
        # series
        CheckConstraint(
            f"LENGTH(series) >= {loco_fld_csr.SERIES.min_len} "
            f"AND LENGTH(series) <= {loco_fld_csr.SERIES.max_len}",
            name="ck_locomotives_series_length",
        ),
        CheckConstraint(
            f"series ~ '{loco_fld_csr.SERIES.pattern}'",
            name="ck_locomotives_series_pattern",
        ),
        # introduced_year
        CheckConstraint(
            f"introduced_year >= {loco_fld_csr.INTRODUCED_YEAR.min_val} "
            f"AND introduced_year <= {loco_fld_csr.INTRODUCED_YEAR.max_val}",
            name="ck_locomotives_introduced_year_range",
        ),
        # retired_year
        CheckConstraint(
            f"retired_year >= {loco_fld_csr.RETIRED_YEAR.min_val} "
            f"AND retired_year <= {loco_fld_csr.RETIRED_YEAR.max_val}",
            name="ck_locomotives_retired_year_range",
        ),
        # nickname
        CheckConstraint(
            f"(nickname IS NULL) "
            f"OR (LENGTH(nickname) >= {loco_fld_csr.NICKNAME.min_len} "
            f"AND LENGTH(nickname) <= {loco_fld_csr.NICKNAME.max_len})",
            name="ck_locomotives_nickname_length",
        ),
        CheckConstraint(
            f"(nickname IS NULL) OR "
            f"(nickname ~ '{loco_fld_csr.NICKNAME.pattern}')",
            name="ck_locomotives_nickname_pattern",
        ),
        # axle
        CheckConstraint(
            f"LENGTH(axle) >= {loco_fld_csr.AXLE.min_len} "
            f"AND LENGTH(axle) <= {loco_fld_csr.AXLE.max_len}",
            name="ck_locomotives_axle_length",
        ),
        # speed
        CheckConstraint(
            f"speed >= {loco_fld_csr.SPEED.min_val} "
            f"AND speed <= {loco_fld_csr.SPEED.max_val}",
            name="ck_locomotives_speed_range",
        ),
        # power
        CheckConstraint(
            f"power >= {loco_fld_csr.POWER.min_val} "
            f"AND power <= {loco_fld_csr.POWER.max_val}",
            name="ck_locomotives_power_range",
        ),
        # weight
        CheckConstraint(
            f"weight >= {loco_fld_csr.WEIGHT.min_val} "
            f"AND weight <= {loco_fld_csr.WEIGHT.max_val}",
            name="ck_locomotives_weight_range",
        ),
        # cross_table_constraints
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
