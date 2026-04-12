from src.feature.common.domain.exception_base import BaseError


class LocoNotFoundError(BaseError):
    message = "Locomotive not found"


class LocoConflictSeriesError(BaseError):
    message = "Locomotive with this series already exists"
