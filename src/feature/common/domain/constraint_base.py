from dataclasses import dataclass


@dataclass(slots=True)
class StringConstraint:
    min_len: int
    max_len: int
    pattern: str | None


@dataclass(slots=True)
class NumberConstraint:
    min_val: int
    max_val: int
