from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.metric_gap_fill import MetricGapFill
from ..models.metric_granularity import MetricGranularity
from ..models.metric_roll_up import MetricRollUp
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateBusinessMetricRequest")


@_attrs_define
class CreateBusinessMetricRequest:
    """
    Attributes:
        workspace_id (str): The workspace to create the business metric in.
        name (str): The business metric's name. Spaces around it are removed. From 1 to 200 characters.
        unit (str): What the metric counts, in the singular, such as `customer` or `transaction`. Spaces around it are
            removed. From 1 to 50 characters.
        label_columns (list[str] | None | Unset): The labels each value can carry, such as `customer` or `region`. They
            cannot change later. Spaces around them are removed, they differ by more than case, and none is `date`, `amount`
            or, for a metric by the hour, `hour`. Left out, there are none. At most 5, each of at most 100 characters.
        roll_up (MetricRollUp | str | Unset): How days add up to a longer period in a cost report: `sum` for a volume
            such as transactions, or `average`, `maximum`, `minimum` or `last` for a count such as active users. Left out,
            it is `sum`. Default: 'sum'.
        gap_fill (MetricGapFill | str | Unset): What a day without a value counts as: `none`, `zero`, or `carryForward`
            for the last value of the 92 days before, which `sum` refuses. Left out, it is `none`. Default: 'none'.
        granularity (MetricGranularity | str | Unset): What each value is for: a `day`, or an `hour` in UTC, which lets
            a cost report by the hour use the metric. It cannot change later. Left out, it is `day`. Default: 'day'.
    """

    workspace_id: str
    name: str
    unit: str
    label_columns: list[str] | None | Unset = UNSET
    roll_up: MetricRollUp | str | Unset = "sum"
    gap_fill: MetricGapFill | str | Unset = "none"
    granularity: MetricGranularity | str | Unset = "day"

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        name = self.name

        unit = self.unit

        label_columns: list[str] | None | Unset
        if isinstance(self.label_columns, Unset):
            label_columns = UNSET
        elif isinstance(self.label_columns, list):
            label_columns = self.label_columns

        else:
            label_columns = self.label_columns

        roll_up = self.roll_up

        gap_fill = self.gap_fill

        granularity = self.granularity

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "name": name,
                "unit": unit,
            }
        )
        if label_columns is not UNSET:
            field_dict["labelColumns"] = label_columns
        if roll_up is not UNSET:
            field_dict["rollUp"] = roll_up
        if gap_fill is not UNSET:
            field_dict["gapFill"] = gap_fill
        if granularity is not UNSET:
            field_dict["granularity"] = granularity

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        name = d.pop("name")

        unit = d.pop("unit")

        def _parse_label_columns(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                label_columns_type_0 = cast(list[str], data)

                return label_columns_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        label_columns = _parse_label_columns(d.pop("labelColumns", UNSET))

        roll_up = d.pop("rollUp", UNSET)

        gap_fill = d.pop("gapFill", UNSET)

        granularity = d.pop("granularity", UNSET)

        create_business_metric_request = cls(
            workspace_id=workspace_id,
            name=name,
            unit=unit,
            label_columns=label_columns,
            roll_up=roll_up,
            gap_fill=gap_fill,
            granularity=granularity,
        )

        return create_business_metric_request
