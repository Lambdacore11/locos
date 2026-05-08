from typing import Annotated

from fastapi import Depends

from src.feature.locomotive.handle.controller import (
    LocoController,
    get_loco_controller,
)

LocoContrDep = Annotated[LocoController, Depends(get_loco_controller)]
