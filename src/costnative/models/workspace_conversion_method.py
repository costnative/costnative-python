from enum import StrEnum


class WorkspaceConversionMethod(StrEnum):
    MONTHLYAVERAGE = "monthlyAverage"
    TRANSACTIONDATE = "transactionDate"

    def __str__(self) -> str:
        return str(self.value)
