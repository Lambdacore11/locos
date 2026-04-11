from typing import Annotated

from fastapi import Depends

from src.feature.locomotive.data.repository import LocoRepo, get_loco_repo

LocoRepoDep = Annotated[LocoRepo, Depends(get_loco_repo)]
