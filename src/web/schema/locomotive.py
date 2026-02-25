from typing import Annotated

from pydantic import BaseModel, Field

from ...constant.enum import LocoTypeEnum

factory = Annotated[str, Field(max_length=100)]
image_url = Annotated[str, Field(max_length=500)]


class LocoBase(BaseModel):
    series: Annotated[
        str, Field(min_length=1, max_length=1, pattern=r"^[А-ЯЁѲV]$")  # noqa: RUF001
    ]
    introduced_year: Annotated[int, Field(ge=1837, le=1917)]
    retired_year: Annotated[int, Field(ge=1837, le=1985)]
    nickname: Annotated[
        str | None, Field(max_length=50, pattern=r"^[А-ЯЁ][а-яё]+$")  # noqa: RUF001
    ] = None
    type: LocoTypeEnum
    axle: Annotated[
        str, Field(min_length=5, max_length=5, pattern=r"^[0-9]-[0-9]-[0-9]$")
    ]
    speed: Annotated[int, Field(gt=0, lt=200)]
    power: Annotated[int, Field(gt=0, lt=2000)]
    weight: Annotated[int, Field(gt=0, lt=200)]
    factories: list[factory]
    images_url: list[image_url] | None


class LocoCreate(LocoBase):
    pass


class LocoUpdate(BaseModel):
    series: Annotated[
        str | None, Field(min_length=1, max_length=1, pattern=r"^[А-ЯЁѲV]$")  # noqa: RUF001
    ] = None
    introduced_year: Annotated[int | None, Field(ge=1837, le=1917)] = None
    retired_year: Annotated[int | None, Field(ge=1837, le=1985)] = None
    nickname: Annotated[
        str | None, Field(max_length=50, pattern=r"^[А-ЯЁ][а-яё]+$'")  # noqa: RUF001
    ] = None
    type: LocoTypeEnum | None = None
    axle: Annotated[
        str | None,
        Field(min_length=5, max_length=5, pattern=r"^[0-9]-[0-9]-[0-9]$'"),
    ] = None
    speed: Annotated[int | None, Field(gt=0, lt=200)] = None
    power: Annotated[int | None, Field(gt=0, lt=2000)] = None
    weight: Annotated[int | None, Field(gt=0, lt=200)] = None
    factories: list[factory]
    images_url: list[image_url] | None


class LocoPublic(LocoBase):
    pass
