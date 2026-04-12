from src.feature.common.domain.constraint_base import (
    NumberConstraint as NumCst,
)
from src.feature.common.domain.constraint_base import (
    StringConstraint as StrCst,
)

SERIES = StrCst(min_len=1, max_len=1, pattern=r"^[А-ЯЁѲV]$")  # noqa: RUF001
INTRODUCED_YEAR = NumCst(min_val=1837, max_val=1917)
RETIRED_YEAR = NumCst(min_val=1837, max_val=1985)
NICKNAME = StrCst(min_len=1, max_len=50, pattern=r"^[А-ЯЁ][а-яё]+$")  # noqa: RUF001
AXLE = StrCst(
    min_len=5,
    max_len=5,
    pattern=r"^[0-9]-[0-9]-[0-9]$",
)
SPEED = NumCst(min_val=1, max_val=200)
POWER = NumCst(min_val=1, max_val=2000)
WEIGHT = NumCst(min_val=1, max_val=200)
FACTORY = StrCst(min_len=1, max_len=100, pattern=None)
IMAGE_URL = StrCst(min_len=1, max_len=500, pattern=None)
