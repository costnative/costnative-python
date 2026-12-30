from enum import StrEnum


class WorkspaceComparisonMode(StrEnum):
    NONE = "none"
    PREVIOUSPERIOD = "previousPeriod"
    SAMEPERIODLASTYEAR = "samePeriodLastYear"

    def __str__(self) -> str:
        return str(self.value)
