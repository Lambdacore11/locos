from typing import Annotated

from fastapi import Depends

from src.feature.locomotive.handle.controller import (
    LocoControler,
    get_loco_controller,
)

LocoContrDep = Annotated[LocoControler, Depends(get_loco_controller)]
