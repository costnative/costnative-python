from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_instant, sent_object
from ..models.metric_gap_fill import MetricGapFill
from ..models.metric_granularity import MetricGranularity
from ..models.metric_roll_up import MetricRollUp

if TYPE_CHECKING:
    from ..models.business_metric_source import BusinessMetricSource


T = TypeVar("T", bound="BusinessMetric")


@_attrs_define
class BusinessMetric:
    """
    Attributes:
        id (str): The business metric's ID.
        workspace_id (str): The workspace the business metric is in.
        name (str): The business metric's name.
        unit (str): What the metric counts, in the singular, such as `customer`.
        label_columns (list[str]): The labels each value can carry, such as `customer` or `region`.
        created_at (datetime.datetime): When the business metric was created.
        updated_at (datetime.datetime | None): When the business metric last changed. Null before the first change.
        roll_up (MetricRollUp | str): How days add up to a longer period in a cost report: `sum`, `average`, `maximum`,
            `minimum` or `last`.
        gap_fill (MetricGapFill | str): What a day without a value counts as: `none`, `zero`, or `carryForward` for the
            last value of the 92 days before.
        granularity (MetricGranularity | str): What each value is for: a `day`, or an `hour` in UTC. A day of a metric
            by the hour is made from its hours as `roll_up` says.
        source (BusinessMetricSource | None): What the metric is filled from: a connection, or the workspace's own AI
            usage. Its values cannot be imported meanwhile. Null when nothing fills it.
    """

    id: str
    workspace_id: str
    name: str
    unit: str
    label_columns: list[str]
    created_at: datetime.datetime
    updated_at: datetime.datetime | None
    roll_up: MetricRollUp | str
    gap_fill: MetricGapFill | str
    granularity: MetricGranularity | str
    source: BusinessMetricSource | None

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        from ..models.business_metric_source import BusinessMetricSource

        id = self.id

        workspace_id = self.workspace_id

        name = self.name

        unit = self.unit

        label_columns = self.label_columns

        created_at = sent_instant("created_at", self.created_at)

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = sent_instant("updated_at", self.updated_at)

        else:
            updated_at = self.updated_at

        roll_up = self.roll_up

        gap_fill = self.gap_fill

        granularity = self.granularity

        source: dict[str, Any] | None
        if isinstance(self.source, (BusinessMetricSource, Mapping)):
            source = sent_object("source", self.source)

        else:
            source = self.source

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "workspaceId": workspace_id,
                "name": name,
                "unit": unit,
                "labelColumns": label_columns,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "rollUp": roll_up,
                "gapFill": gap_fill,
                "granularity": granularity,
                "source": source,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.business_metric_source import BusinessMetricSource

        d = dict(src_dict)
        id = d.pop("id")

        workspace_id = d.pop("workspaceId")

        name = d.pop("name")

        unit = d.pop("unit")

        label_columns = cast(list[str], d.pop("labelColumns"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))

        roll_up = d.pop("rollUp")

        gap_fill = d.pop("gapFill")

        granularity = d.pop("granularity")

        def _parse_source(data: object) -> BusinessMetricSource | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                source_type_0 = BusinessMetricSource.from_dict(data)

                return source_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BusinessMetricSource | None, data)

        source = _parse_source(d.pop("source"))

        business_metric = cls(
            id=id,
            workspace_id=workspace_id,
            name=name,
            unit=unit,
            label_columns=label_columns,
            created_at=created_at,
            updated_at=updated_at,
            roll_up=roll_up,
            gap_fill=gap_fill,
            granularity=granularity,
            source=source,
        )

        return business_metric
