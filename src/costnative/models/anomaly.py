from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_day, sent_instant, sent_object
from ..models.anomaly_severity import AnomalySeverity
from ..models.anomaly_status import AnomalyStatus
from ..models.anomaly_status_reason import AnomalyStatusReason
from ..models.anomaly_type import AnomalyType

if TYPE_CHECKING:
    from ..models.anomaly_main_part import AnomalyMainPart
    from ..models.anomaly_resource_contributor import AnomalyResourceContributor
    from ..models.anomaly_sku_contributor import AnomalySkuContributor
    from ..models.cost_change_split import CostChangeSplit


T = TypeVar("T", bound="Anomaly")


@_attrs_define
class Anomaly:
    """
    Attributes:
        id (str): The anomaly's ID.
        workspace_id (str): The workspace the anomaly is in. A connection in two workspaces has an anomaly in each.
        connection_id (str): The connection the anomaly comes from.
        anomaly_date (datetime.date): The day the cost was charged for. For a `lastingIncrease`, the day it was
            confirmed on.
        rise_start_date (datetime.date | None): About when a `lastingIncrease` began. For a cost that grew slowly, it is
            the middle of the rise. Null for every other type.
        service_name (str): The provider's name for the service.
        region (None | str): The region that holds more than half of the increase. Null when none does.
        type_ (AnomalyType | str): What was found: `spike`, a day far above the 30 days before, `newSpend`, a service or
            region that had no cost in the three months before, or `lastingIncrease`, a cost that rose and stayed up for
            four weeks. More types can be added.
        severity (AnomalySeverity | str): How far the cost is above what was expected, from `low` through `medium` and
            `high` to `critical`.
        expected_cost (str): What the day was expected to cost, in `currency`. For `newSpend`, the day's cost without
            the new part. For a `lastingIncrease`, the cost a day before the rise.
        actual_cost (str): What the day cost, in `currency`. For a `lastingIncrease`, the cost a day over the four weeks
            after the rise.
        deviation_percent (float | None): How far the actual cost is above the expected cost, in percent. Null when no
            cost was expected, so there is nothing to be a percent of.
        description (str): What happened, in words for a person to read.
        currency (str): The currency the provider bills in, as an ISO 4217 code. The amounts are in it.
        status (AnomalyStatus | str): Where the anomaly stands: `open`, `acknowledged`, `archived` or `ignored`.
        status_reason (AnomalyStatusReason | str | None): Why Costnative archived it by itself: `expired` when nobody
            answered it in time, `restated` when corrected billing data no longer shows it, or `ended` when a lasting
            increase lost at least half of its rise. Null when it did not.
        ignore_reason (None | str): Why it is ignored, in the words of whoever did. Null unless `status` is `ignored`.
        acknowledged_at (datetime.datetime | None): When it was acknowledged. Null unless `status` is `acknowledged`.
        detected_at (datetime.datetime): When the anomaly was found.
        attributed_resource_id (None | str): The ID on the provider's bill of the resource that holds more than half of
            the increase. Null when none does.
        resource_contributors (list[AnomalyResourceContributor]): The resources that added most to the increase, largest
            first. At most 3.
        attributed_sku (None | str): The SKU that holds more than half of the increase, such as an AWS usage type, as a
            cost report grouped by SKU names it. Null when none does.
        sku_contributors (list[AnomalySkuContributor]): The SKUs that added most to the increase, largest first. At most
            3.
        owner_segment_id (None | str): The segment that holds more than half of the increase. Its notification channels,
            or its team's, were told too. Null when none does.
        rise_split (CostChangeSplit | None): What a `lastingIncrease` is made of, in amounts a day: the four weeks after
            the rise less the eight before it. Null for every other type, and when the bill does not say enough to compare.
        main_part (AnomalyMainPart | None): The part that makes up more than half of a `lastingIncrease`. Null when none
            does.
    """

    id: str
    workspace_id: str
    connection_id: str
    anomaly_date: datetime.date
    rise_start_date: datetime.date | None
    service_name: str
    region: None | str
    type_: AnomalyType | str
    severity: AnomalySeverity | str
    expected_cost: str
    actual_cost: str
    deviation_percent: float | None
    description: str
    currency: str
    status: AnomalyStatus | str
    status_reason: AnomalyStatusReason | str | None
    ignore_reason: None | str
    acknowledged_at: datetime.datetime | None
    detected_at: datetime.datetime
    attributed_resource_id: None | str
    resource_contributors: list[AnomalyResourceContributor]
    attributed_sku: None | str
    sku_contributors: list[AnomalySkuContributor]
    owner_segment_id: None | str
    rise_split: CostChangeSplit | None
    main_part: AnomalyMainPart | None

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        from ..models.anomaly_main_part import AnomalyMainPart
        from ..models.cost_change_split import CostChangeSplit

        id = self.id

        workspace_id = self.workspace_id

        connection_id = self.connection_id

        anomaly_date = sent_day("anomaly_date", self.anomaly_date)

        rise_start_date: None | str
        if isinstance(self.rise_start_date, datetime.date):
            rise_start_date = sent_day("rise_start_date", self.rise_start_date)

        else:
            rise_start_date = self.rise_start_date

        service_name = self.service_name

        region: None | str
        region = self.region

        type_ = self.type_

        severity = self.severity

        expected_cost = self.expected_cost

        actual_cost = self.actual_cost

        deviation_percent: float | None
        deviation_percent = self.deviation_percent

        description = self.description

        currency = self.currency

        status = self.status

        status_reason: None | str
        status_reason = self.status_reason

        ignore_reason: None | str
        ignore_reason = self.ignore_reason

        acknowledged_at: None | str
        if isinstance(self.acknowledged_at, datetime.datetime):
            acknowledged_at = sent_instant("acknowledged_at", self.acknowledged_at)

        else:
            acknowledged_at = self.acknowledged_at

        detected_at = sent_instant("detected_at", self.detected_at)

        attributed_resource_id: None | str
        attributed_resource_id = self.attributed_resource_id

        resource_contributors = []
        for resource_contributors_item_data in self.resource_contributors:
            resource_contributors_item = sent_object(
                "resource_contributors_item_data", resource_contributors_item_data
            )

            resource_contributors.append(resource_contributors_item)

        attributed_sku: None | str
        attributed_sku = self.attributed_sku

        sku_contributors = []
        for sku_contributors_item_data in self.sku_contributors:
            sku_contributors_item = sent_object(
                "sku_contributors_item_data", sku_contributors_item_data
            )

            sku_contributors.append(sku_contributors_item)

        owner_segment_id: None | str
        owner_segment_id = self.owner_segment_id

        rise_split: dict[str, Any] | None
        if isinstance(self.rise_split, (CostChangeSplit, Mapping)):
            rise_split = sent_object("rise_split", self.rise_split)

        else:
            rise_split = self.rise_split

        main_part: dict[str, Any] | None
        if isinstance(self.main_part, (AnomalyMainPart, Mapping)):
            main_part = sent_object("main_part", self.main_part)

        else:
            main_part = self.main_part

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "workspaceId": workspace_id,
                "connectionId": connection_id,
                "anomalyDate": anomaly_date,
                "riseStartDate": rise_start_date,
                "serviceName": service_name,
                "region": region,
                "type": type_,
                "severity": severity,
                "expectedCost": expected_cost,
                "actualCost": actual_cost,
                "deviationPercent": deviation_percent,
                "description": description,
                "currency": currency,
                "status": status,
                "statusReason": status_reason,
                "ignoreReason": ignore_reason,
                "acknowledgedAt": acknowledged_at,
                "detectedAt": detected_at,
                "attributedResourceId": attributed_resource_id,
                "resourceContributors": resource_contributors,
                "attributedSku": attributed_sku,
                "skuContributors": sku_contributors,
                "ownerSegmentId": owner_segment_id,
                "riseSplit": rise_split,
                "mainPart": main_part,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.anomaly_main_part import AnomalyMainPart
        from ..models.anomaly_resource_contributor import AnomalyResourceContributor
        from ..models.anomaly_sku_contributor import AnomalySkuContributor
        from ..models.cost_change_split import CostChangeSplit

        d = dict(src_dict)
        id = d.pop("id")

        workspace_id = d.pop("workspaceId")

        connection_id = d.pop("connectionId")

        anomaly_date = datetime.date.fromisoformat(d.pop("anomalyDate"))

        def _parse_rise_start_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                rise_start_date_type_0 = datetime.date.fromisoformat(data)

                return rise_start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        rise_start_date = _parse_rise_start_date(d.pop("riseStartDate"))

        service_name = d.pop("serviceName")

        def _parse_region(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        region = _parse_region(d.pop("region"))

        type_ = d.pop("type")

        severity = d.pop("severity")

        expected_cost = d.pop("expectedCost")

        actual_cost = d.pop("actualCost")

        def _parse_deviation_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        deviation_percent = _parse_deviation_percent(d.pop("deviationPercent"))

        description = d.pop("description")

        currency = d.pop("currency")

        status = d.pop("status")

        def _parse_status_reason(data: object) -> AnomalyStatusReason | str | None:
            if data is None:
                return data
            return cast(AnomalyStatusReason | str | None, data)

        status_reason = _parse_status_reason(d.pop("statusReason"))

        def _parse_ignore_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ignore_reason = _parse_ignore_reason(d.pop("ignoreReason"))

        def _parse_acknowledged_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                acknowledged_at_type_0 = datetime.datetime.fromisoformat(data)

                return acknowledged_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        acknowledged_at = _parse_acknowledged_at(d.pop("acknowledgedAt"))

        detected_at = datetime.datetime.fromisoformat(d.pop("detectedAt"))

        def _parse_attributed_resource_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        attributed_resource_id = _parse_attributed_resource_id(
            d.pop("attributedResourceId")
        )

        resource_contributors = []
        _resource_contributors = d.pop("resourceContributors")
        for resource_contributors_item_data in _resource_contributors:
            resource_contributors_item = AnomalyResourceContributor.from_dict(
                resource_contributors_item_data
            )

            resource_contributors.append(resource_contributors_item)

        def _parse_attributed_sku(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        attributed_sku = _parse_attributed_sku(d.pop("attributedSku"))

        sku_contributors = []
        _sku_contributors = d.pop("skuContributors")
        for sku_contributors_item_data in _sku_contributors:
            sku_contributors_item = AnomalySkuContributor.from_dict(
                sku_contributors_item_data
            )

            sku_contributors.append(sku_contributors_item)

        def _parse_owner_segment_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        owner_segment_id = _parse_owner_segment_id(d.pop("ownerSegmentId"))

        def _parse_rise_split(data: object) -> CostChangeSplit | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rise_split_type_0 = CostChangeSplit.from_dict(data)

                return rise_split_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostChangeSplit | None, data)

        rise_split = _parse_rise_split(d.pop("riseSplit"))

        def _parse_main_part(data: object) -> AnomalyMainPart | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                main_part_type_0 = AnomalyMainPart.from_dict(data)

                return main_part_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AnomalyMainPart | None, data)

        main_part = _parse_main_part(d.pop("mainPart"))

        anomaly = cls(
            id=id,
            workspace_id=workspace_id,
            connection_id=connection_id,
            anomaly_date=anomaly_date,
            rise_start_date=rise_start_date,
            service_name=service_name,
            region=region,
            type_=type_,
            severity=severity,
            expected_cost=expected_cost,
            actual_cost=actual_cost,
            deviation_percent=deviation_percent,
            description=description,
            currency=currency,
            status=status,
            status_reason=status_reason,
            ignore_reason=ignore_reason,
            acknowledged_at=acknowledged_at,
            detected_at=detected_at,
            attributed_resource_id=attributed_resource_id,
            resource_contributors=resource_contributors,
            attributed_sku=attributed_sku,
            sku_contributors=sku_contributors,
            owner_segment_id=owner_segment_id,
            rise_split=rise_split,
            main_part=main_part,
        )

        return anomaly
