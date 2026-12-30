from enum import StrEnum


class BigQueryJobSort(StrEnum):
    COMPUTEINTENSITY = "computeIntensity"
    COST = "cost"

    def __str__(self) -> str:
        return str(self.value)
