from __future__ import annotations

import datetime
import decimal
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_decimal, sent_object
from ..models.cost_alert_severity import CostAlertSeverity
from ..models.cost_alert_type import CostAlertType
from ..models.cost_basis import CostBasis
from ..models.notification_channel_type import NotificationChannelType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cost_alert_condition_request import CostAlertConditionRequest
    from ..models.cost_alert_message_block_request import CostAlertMessageBlockRequest
    from ..models.cost_alert_threshold_request import CostAlertThresholdRequest
    from ..models.cost_alert_unit_cost_request import CostAlertUnitCostRequest
    from ..models.report_grouping_request import ReportGroupingRequest


T = TypeVar("T", bound="PreviewCostAlertRequest")


@_attrs_define
class PreviewCostAlertRequest:
    """
    Attributes:
        workspace_id (str): The workspace to read.
        type_ (CostAlertType | str): What the alert watches: `cost`, the figure `condition` describes, `tagCoverage`,
            the workspace's tag coverage falling under a percent, or `anomaly`, a day out of a value's usual pattern. A
            `tagCoverage` alert cannot be previewed.
        threshold (CostAlertThresholdRequest): The figure that sets the alert off, as exactly one of `amount`, `percent`
            and `percentagePoints`. Which one the alert takes follows from `type_` and `condition`. Any other is refused.
        min_amount (decimal.Decimal | str | None | Unset): The smallest change worth an alert, in the alert's currency,
            in `usageUnit` for a condition on `usage`, or in percentage points for one on `grossMargin`. Only a condition
            that compares and has a threshold in percent takes one. Above 0, below 10^20 and with at most 8 decimal places.
            Left out, every change counts.
        connection_ids (list[str] | None | Unset): The connections whose cost counts. Left out or null, all of the
            workspace's do. From 1 to 100.
        filter_ (None | str | Unset): Which cost counts, as CQL such as `costs.provider = 'aws'` or as the cost filter
            document. Left out, all of the workspace's cost does.
        day_count (int | None | Unset): How many days to replay, up to the last day whose cost has settled. Left out, it
            is `45`. From 1 to 90.
        condition (CostAlertConditionRequest | None | Unset): What a `cost` alert measures and when it is set off.
            Required for that kind, refused for the others. The preview takes a condition on `cost` or `usage`, or on
            `unitCost` with `comparisonMode` `none`.
        group_by (list[ReportGroupingRequest] | None | Unset): The dimension whose values are checked one by one, each
            setting the alert off on its own. Required for `anomaly`, and otherwise only for a condition on cost without
            `daysOfWeek` or a second filter. The preview reads the eight largest. Left out or empty, one figure is checked.
            At most 1.
        unit_cost (CostAlertUnitCostRequest | None | Unset): What the cost is divided by. Required for a condition on
            `unitCost`, refused for every other alert.
        include_unsettled_days (bool | Unset): Whether yesterday and today are checked too, while their cost is still
            arriving, so a rise is told sooner. Only the cost that has arrived counts. Taken by `anomaly` and by a condition
            on `cost` whose direction is `increases` and that has no second filter. Left out, it is `false`. The preview
            judges whole days, so the alert itself can come up to two days sooner. Default: False.
        consecutive_days (int | Unset): On how many days in a row the threshold has to be crossed before it sets the
            alert off. An `anomaly` alert takes only `1`. Left out, it is `1`. From 1 to 6. Default: 1.
        min_spend (decimal.Decimal | str | None | Unset): The smallest cost worth an alert, in the alert's currency. The
            larger of the two costs compared has to reach it, for each value of the grouping on its own. Only a condition on
            `cost` that compares and has a threshold in percent takes one. Above 0, below 10^20 and with at most 8 decimal
            places. Left out, every cost counts.
        new_value_days (int | None | Unset): After how many days without cost a value counts as new again, so that an
            `anomaly` alert tells of it. Every other kind refuses it. Left out, new values are not told. From 7 to 90.
        name (None | str | Unset): The cost alert's name, which the message states. Left out, it is `Preview`.
        severity (CostAlertSeverity | str | Unset): How urgent the alert is: `info`, `warning` or `critical`. Its
            messages and webhooks say so. Left out, it is `warning`. Default: 'warning'.
        message_date (datetime.date | None | Unset): The day whose message to show. It has to be a day on which the
            alert would have been sent. Left out, it is the latest one.
        message_note (None | str | Unset): A note for the message the alert sends, on one line. Everyone who reads the
            channel sees it. Spaces around it are dropped, and an empty one is refused. Left out, there is none. At most 300
            characters.
        notify_user_id (None | str | Unset): The member the message names, and mentions in Slack when they linked their
            account. One who cannot see the workspace is left out of the message. Left out, it names nobody.
        channel_type (None | NotificationChannelType | str | Unset): The kind of notification channel to write the
            message for: `email`, `slack`, `teams` or `webhook`. Left out, it is `email`.
        saved_filter_id (None | str | Unset): The saved filter the cost is read through, on top of the alert's own
            filter. A later change to the saved filter changes what the alert measures. The token also needs
            `viewCostReports` on the workspace. Left out, there is none.
        cost_basis (CostBasis | str | None | Unset): Which cost the alert measures: `billed`, `effective`, `list` or
            `contracted`. Refused for `tagCoverage`, `anomaly` and a condition on `commitmentCoverage` or `usage`. Left out,
            it is `effective`.
        blocks (list[CostAlertMessageBlockRequest] | None | Unset): The breakdowns the message adds after its figures,
            in order: `topGroups` for the largest groups, and `changes` for what changed most, which only an alert that
            compares two windows takes. Left out, there are none. At most 3.
    """

    workspace_id: str
    type_: CostAlertType | str
    threshold: CostAlertThresholdRequest
    min_amount: decimal.Decimal | str | None | Unset = UNSET
    connection_ids: list[str] | None | Unset = UNSET
    filter_: None | str | Unset = UNSET
    day_count: int | None | Unset = UNSET
    condition: CostAlertConditionRequest | None | Unset = UNSET
    group_by: list[ReportGroupingRequest] | None | Unset = UNSET
    unit_cost: CostAlertUnitCostRequest | None | Unset = UNSET
    include_unsettled_days: bool | Unset = False
    consecutive_days: int | Unset = 1
    min_spend: decimal.Decimal | str | None | Unset = UNSET
    new_value_days: int | None | Unset = UNSET
    name: None | str | Unset = UNSET
    severity: CostAlertSeverity | str | Unset = "warning"
    message_date: datetime.date | None | Unset = UNSET
    message_note: None | str | Unset = UNSET
    notify_user_id: None | str | Unset = UNSET
    channel_type: None | NotificationChannelType | str | Unset = UNSET
    saved_filter_id: None | str | Unset = UNSET
    cost_basis: CostBasis | str | None | Unset = UNSET
    blocks: list[CostAlertMessageBlockRequest] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.cost_alert_condition_request import CostAlertConditionRequest
        from ..models.cost_alert_unit_cost_request import CostAlertUnitCostRequest

        workspace_id = self.workspace_id

        type_ = self.type_

        threshold = sent_object("threshold", self.threshold)

        min_amount: None | str | Unset
        if isinstance(self.min_amount, Unset):
            min_amount = UNSET
        elif isinstance(self.min_amount, (decimal.Decimal, float, int)):
            min_amount = sent_decimal("min_amount", self.min_amount)

        else:
            min_amount = self.min_amount

        connection_ids: list[str] | None | Unset
        if isinstance(self.connection_ids, Unset):
            connection_ids = UNSET
        elif isinstance(self.connection_ids, list):
            connection_ids = self.connection_ids

        else:
            connection_ids = self.connection_ids

        filter_: None | str | Unset
        if isinstance(self.filter_, Unset):
            filter_ = UNSET
        else:
            filter_ = self.filter_

        day_count: int | None | Unset
        if isinstance(self.day_count, Unset):
            day_count = UNSET
        else:
            day_count = self.day_count

        condition: dict[str, Any] | None | Unset
        if isinstance(self.condition, Unset):
            condition = UNSET
        elif isinstance(self.condition, (CostAlertConditionRequest, Mapping)):
            condition = sent_object("condition", self.condition)

        else:
            condition = self.condition

        group_by: list[dict[str, Any]] | None | Unset
        if isinstance(self.group_by, Unset):
            group_by = UNSET
        elif isinstance(self.group_by, list):
            group_by = []
            for group_by_type_0_item_data in self.group_by:
                group_by_type_0_item = sent_object(
                    "group_by_type_0_item_data", group_by_type_0_item_data
                )

                group_by.append(group_by_type_0_item)

        else:
            group_by = self.group_by

        unit_cost: dict[str, Any] | None | Unset
        if isinstance(self.unit_cost, Unset):
            unit_cost = UNSET
        elif isinstance(self.unit_cost, (CostAlertUnitCostRequest, Mapping)):
            unit_cost = sent_object("unit_cost", self.unit_cost)

        else:
            unit_cost = self.unit_cost

        include_unsettled_days = self.include_unsettled_days

        consecutive_days = self.consecutive_days

        min_spend: None | str | Unset
        if isinstance(self.min_spend, Unset):
            min_spend = UNSET
        elif isinstance(self.min_spend, (decimal.Decimal, float, int)):
            min_spend = sent_decimal("min_spend", self.min_spend)

        else:
            min_spend = self.min_spend

        new_value_days: int | None | Unset
        if isinstance(self.new_value_days, Unset):
            new_value_days = UNSET
        else:
            new_value_days = self.new_value_days

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        severity = self.severity

        message_date: None | str | Unset
        if isinstance(self.message_date, Unset):
            message_date = UNSET
        elif isinstance(self.message_date, datetime.date):
            message_date = sent_day("message_date", self.message_date)

        else:
            message_date = self.message_date

        message_note: None | str | Unset
        if isinstance(self.message_note, Unset):
            message_note = UNSET
        else:
            message_note = self.message_note

        notify_user_id: None | str | Unset
        if isinstance(self.notify_user_id, Unset):
            notify_user_id = UNSET
        else:
            notify_user_id = self.notify_user_id

        channel_type: None | str | Unset
        if isinstance(self.channel_type, Unset):
            channel_type = UNSET
        else:
            channel_type = self.channel_type

        saved_filter_id: None | str | Unset
        if isinstance(self.saved_filter_id, Unset):
            saved_filter_id = UNSET
        else:
            saved_filter_id = self.saved_filter_id

        cost_basis: None | str | Unset
        if isinstance(self.cost_basis, Unset):
            cost_basis = UNSET
        else:
            cost_basis = self.cost_basis

        blocks: list[dict[str, Any]] | None | Unset
        if isinstance(self.blocks, Unset):
            blocks = UNSET
        elif isinstance(self.blocks, list):
            blocks = []
            for blocks_type_0_item_data in self.blocks:
                blocks_type_0_item = sent_object(
                    "blocks_type_0_item_data", blocks_type_0_item_data
                )

                blocks.append(blocks_type_0_item)

        else:
            blocks = self.blocks

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "type": type_,
                "threshold": threshold,
            }
        )
        if min_amount is not UNSET:
            field_dict["minAmount"] = min_amount
        if connection_ids is not UNSET:
            field_dict["connectionIds"] = connection_ids
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if day_count is not UNSET:
            field_dict["dayCount"] = day_count
        if condition is not UNSET:
            field_dict["condition"] = condition
        if group_by is not UNSET:
            field_dict["groupBy"] = group_by
        if unit_cost is not UNSET:
            field_dict["unitCost"] = unit_cost
        if include_unsettled_days is not UNSET:
            field_dict["includeUnsettledDays"] = include_unsettled_days
        if consecutive_days is not UNSET:
            field_dict["consecutiveDays"] = consecutive_days
        if min_spend is not UNSET:
            field_dict["minSpend"] = min_spend
        if new_value_days is not UNSET:
            field_dict["newValueDays"] = new_value_days
        if name is not UNSET:
            field_dict["name"] = name
        if severity is not UNSET:
            field_dict["severity"] = severity
        if message_date is not UNSET:
            field_dict["messageDate"] = message_date
        if message_note is not UNSET:
            field_dict["messageNote"] = message_note
        if notify_user_id is not UNSET:
            field_dict["notifyUserId"] = notify_user_id
        if channel_type is not UNSET:
            field_dict["channelType"] = channel_type
        if saved_filter_id is not UNSET:
            field_dict["savedFilterId"] = saved_filter_id
        if cost_basis is not UNSET:
            field_dict["costBasis"] = cost_basis
        if blocks is not UNSET:
            field_dict["blocks"] = blocks

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_alert_condition_request import CostAlertConditionRequest
        from ..models.cost_alert_message_block_request import (
            CostAlertMessageBlockRequest,
        )
        from ..models.cost_alert_threshold_request import CostAlertThresholdRequest
        from ..models.cost_alert_unit_cost_request import CostAlertUnitCostRequest
        from ..models.report_grouping_request import ReportGroupingRequest

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        type_ = d.pop("type")

        threshold = CostAlertThresholdRequest.from_dict(d.pop("threshold"))

        def _parse_min_amount(data: object) -> decimal.Decimal | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(decimal.Decimal | str | None | Unset, data)

        min_amount = _parse_min_amount(d.pop("minAmount", UNSET))

        def _parse_connection_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                connection_ids_type_0 = cast(list[str], data)

                return connection_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        connection_ids = _parse_connection_ids(d.pop("connectionIds", UNSET))

        def _parse_filter_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filter_ = _parse_filter_(d.pop("filter", UNSET))

        def _parse_day_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        day_count = _parse_day_count(d.pop("dayCount", UNSET))

        def _parse_condition(data: object) -> CostAlertConditionRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                condition_type_0 = CostAlertConditionRequest.from_dict(data)

                return condition_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostAlertConditionRequest | None | Unset, data)

        condition = _parse_condition(d.pop("condition", UNSET))

        def _parse_group_by(data: object) -> list[ReportGroupingRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                group_by_type_0 = []
                _group_by_type_0 = data
                for group_by_type_0_item_data in _group_by_type_0:
                    group_by_type_0_item = ReportGroupingRequest.from_dict(
                        group_by_type_0_item_data
                    )

                    group_by_type_0.append(group_by_type_0_item)

                return group_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReportGroupingRequest] | None | Unset, data)

        group_by = _parse_group_by(d.pop("groupBy", UNSET))

        def _parse_unit_cost(data: object) -> CostAlertUnitCostRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                unit_cost_type_0 = CostAlertUnitCostRequest.from_dict(data)

                return unit_cost_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostAlertUnitCostRequest | None | Unset, data)

        unit_cost = _parse_unit_cost(d.pop("unitCost", UNSET))

        include_unsettled_days = d.pop("includeUnsettledDays", UNSET)

        consecutive_days = d.pop("consecutiveDays", UNSET)

        def _parse_min_spend(data: object) -> decimal.Decimal | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(decimal.Decimal | str | None | Unset, data)

        min_spend = _parse_min_spend(d.pop("minSpend", UNSET))

        def _parse_new_value_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        new_value_days = _parse_new_value_days(d.pop("newValueDays", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        severity = d.pop("severity", UNSET)

        def _parse_message_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                message_date_type_0 = datetime.date.fromisoformat(data)

                return message_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        message_date = _parse_message_date(d.pop("messageDate", UNSET))

        def _parse_message_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message_note = _parse_message_note(d.pop("messageNote", UNSET))

        def _parse_notify_user_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notify_user_id = _parse_notify_user_id(d.pop("notifyUserId", UNSET))

        def _parse_channel_type(
            data: object,
        ) -> None | NotificationChannelType | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | NotificationChannelType | str | Unset, data)

        channel_type = _parse_channel_type(d.pop("channelType", UNSET))

        def _parse_saved_filter_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        saved_filter_id = _parse_saved_filter_id(d.pop("savedFilterId", UNSET))

        def _parse_cost_basis(data: object) -> CostBasis | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(CostBasis | str | None | Unset, data)

        cost_basis = _parse_cost_basis(d.pop("costBasis", UNSET))

        def _parse_blocks(
            data: object,
        ) -> list[CostAlertMessageBlockRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                blocks_type_0 = []
                _blocks_type_0 = data
                for blocks_type_0_item_data in _blocks_type_0:
                    blocks_type_0_item = CostAlertMessageBlockRequest.from_dict(
                        blocks_type_0_item_data
                    )

                    blocks_type_0.append(blocks_type_0_item)

                return blocks_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CostAlertMessageBlockRequest] | None | Unset, data)

        blocks = _parse_blocks(d.pop("blocks", UNSET))

        preview_cost_alert_request = cls(
            workspace_id=workspace_id,
            type_=type_,
            threshold=threshold,
            min_amount=min_amount,
            connection_ids=connection_ids,
            filter_=filter_,
            day_count=day_count,
            condition=condition,
            group_by=group_by,
            unit_cost=unit_cost,
            include_unsettled_days=include_unsettled_days,
            consecutive_days=consecutive_days,
            min_spend=min_spend,
            new_value_days=new_value_days,
            name=name,
            severity=severity,
            message_date=message_date,
            message_note=message_note,
            notify_user_id=notify_user_id,
            channel_type=channel_type,
            saved_filter_id=saved_filter_id,
            cost_basis=cost_basis,
            blocks=blocks,
        )

        return preview_cost_alert_request
