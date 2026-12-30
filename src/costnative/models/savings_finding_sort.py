from enum import StrEnum


class SavingsFindingSort(StrEnum):
    LARGESTSAVING = "largestSaving"
    NEWEST = "newest"

    def __str__(self) -> str:
        return str(self.value)
