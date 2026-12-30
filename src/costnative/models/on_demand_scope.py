from enum import StrEnum


class OnDemandScope(StrEnum):
    ALL = "all"
    ELIGIBLE = "eligible"

    def __str__(self) -> str:
        return str(self.value)
