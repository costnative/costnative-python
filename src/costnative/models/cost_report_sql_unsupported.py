from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CostReportSqlUnsupported")


@_attrs_define
class CostReportSqlUnsupported:
    """
    Attributes:
        setting (str): The setting: `settings.measure`, `settings.unitCost`, `settings.costBasis`, `settings.series`,
            `settings.formula` or `granularity` of the report, `groupBy.` or `filter.` before a dimension, such as
            `groupBy.segment`, the workspace's `spreadCommitmentDiscounts`, or `costAdjustments` for the organization's cost
            adjustments.
        reason (str): Why, in one sentence for a person to read.
    """

    setting: str
    reason: str

    def to_dict(self) -> dict[str, Any]:
        setting = self.setting

        reason = self.reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "setting": setting,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        setting = d.pop("setting")

        reason = d.pop("reason")

        cost_report_sql_unsupported = cls(
            setting=setting,
            reason=reason,
        )

        return cost_report_sql_unsupported
