from typing import Annotated
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator

from src.feature.locomotive.domain import (
    constraint as loco_fld_csr,
)
from src.feature.locomotive.domain.enum import LocoOrderEnum, LocoTypeEnum


class _LocoFields:
    series = Field(
        min_length=loco_fld_csr.SERIES.min_len,
        max_length=loco_fld_csr.SERIES.max_len,
        pattern=loco_fld_csr.SERIES.pattern,
    )
    introduced_year = Field(
        ge=loco_fld_csr.INTRODUCED_YEAR.min_val,
        le=loco_fld_csr.INTRODUCED_YEAR.max_val,
    )
    retired_year = Field(
        ge=loco_fld_csr.RETIRED_YEAR.min_val,
        le=loco_fld_csr.RETIRED_YEAR.max_val,
    )
    nickname = Field(
        min_length=loco_fld_csr.NICKNAME.min_len,
        max_length=loco_fld_csr.NICKNAME.max_len,
        pattern=loco_fld_csr.NICKNAME.pattern,
    )
    axle = Field(
        min_length=loco_fld_csr.AXLE.min_len,
        max_length=loco_fld_csr.AXLE.max_len,
        pattern=loco_fld_csr.AXLE.pattern,
    )
    speed = Field(
        ge=loco_fld_csr.SPEED.min_val,
        le=loco_fld_csr.SPEED.max_val,
    )
    power = Field(
        ge=loco_fld_csr.POWER.min_val,
        le=loco_fld_csr.POWER.max_val,
    )
    weight = Field(
        ge=loco_fld_csr.WEIGHT.min_val,
        le=loco_fld_csr.WEIGHT.max_val,
    )
    factory = Field(
        min_length=loco_fld_csr.FACTORY.min_len,
        max_length=loco_fld_csr.FACTORY.max_len,
    )
    image_url = Field(
        min_length=loco_fld_csr.IMAGE_URL.min_len,
        max_length=loco_fld_csr.IMAGE_URL.max_len,
    )


_FactoryItem = Annotated[str, _LocoFields.factory]
_ImageUrlItem = Annotated[str, _LocoFields.image_url]


class _LocoCore(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, from_attributes=True)

    nickname: Annotated[str | None, _LocoFields.nickname] = None

    @field_validator("nickname", mode="before")
    @classmethod
    def normalize_nickname(cls, val: str | None) -> str | None:
        if not val:
            return None
        return val.lower().capitalize()


class _LocoBase(_LocoCore):
    series: Annotated[str, _LocoFields.series]
    introduced_year: Annotated[int, _LocoFields.introduced_year]
    retired_year: Annotated[int, _LocoFields.retired_year]
    type: LocoTypeEnum
    axle: Annotated[str, _LocoFields.axle]
    speed: Annotated[int, _LocoFields.speed]
    power: Annotated[int, _LocoFields.power]
    weight: Annotated[int, _LocoFields.weight]
    factories: list[_FactoryItem]
    images_url: list[_ImageUrlItem] | None = None

    @field_validator("series", mode="before")
    @classmethod
    def normalize_series(cls, val: str) -> str:
        return val.upper()


class LocoCreate(_LocoBase): ...


class LocoResponse(_LocoBase):
    id: UUID


class _LocoOptionalBase(_LocoCore):
    introduced_year: Annotated[int | None, _LocoFields.introduced_year] = None
    retired_year: Annotated[int | None, _LocoFields.retired_year] = None
    type: LocoTypeEnum | None = None
    axle: Annotated[str | None, _LocoFields.axle] = None
    speed: Annotated[int | None, _LocoFields.speed] = None
    power: Annotated[int | None, _LocoFields.power] = None
    weight: Annotated[int | None, _LocoFields.weight] = None


class LocoUpdate(_LocoOptionalBase):
    series: Annotated[str | None, _LocoFields.series] = None
    factories: list[_FactoryItem] | None = None
    images_url: list[_ImageUrlItem] | None = None

    @field_validator("series", mode="before")
    @classmethod
    def normalize_series(cls, val: str | None) -> str | None:
        if not val:
            return None
        return val.upper()


class LocoQuery(_LocoOptionalBase):
    factory: Annotated[str | None, _LocoFields.factory] = None
    limit: Annotated[int, Field(ge=1, le=100)] = 10
    offset: Annotated[int, Field(ge=0)] = 0
    order_by: LocoOrderEnum | None = None

    @field_validator("factory", mode="before")
    @classmethod
    def normalize_factory(cls, val: str | None) -> str | None:
        if not val:
            return None
        return val.strip().lower().capitalize()
