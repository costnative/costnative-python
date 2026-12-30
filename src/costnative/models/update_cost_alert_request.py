from __future__ import annotations

import datetime
import decimal
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_decimal, sent_instant, sent_object
from ..models.cost_alert_severity import CostAlertSeverity
from ..models.cost_alert_type import CostAlertType
from ..models.cost_basis import CostBasis
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cost_alert_message_block_request import CostAlertMessageBlockRequest
    from ..models.cost_alert_threshold_request import CostAlertThresholdRequest
    from ..models.report_grouping_request import ReportGroupingRequest
    from ..models.update_cost_alert_condition_request import (
        UpdateCostAlertConditionRequest,
    )
    from ..models.update_cost_alert_unit_cost_request import (
        UpdateCostAlertUnitCostRequest,
    )


T = TypeVar("T", bound="UpdateCostAlertRequest")


@_attrs_define
class UpdateCostAlertRequest:
    """
    Attributes:
        name (str | Unset): The cost alert's name. Left out, it stays as it is. At most 255 characters.
        type_ (CostAlertType | str | Unset): What the alert watches: `cost`, the figure `condition` describes,
            `tagCoverage`, the workspace's tag coverage falling under a percent, or `anomaly`, a day out of a value's usual
            pattern. A new kind needs `threshold` with it and drops the settings only the old one takes. Left out, it stays
            as it is.
        threshold (CostAlertThresholdRequest | Unset): The figure that sets the alert off, as exactly one of `amount`,
            `percent` and `percentagePoints`, in place of the current one. Which one the alert takes follows from `type_`
            and `condition`. Any other is refused. Left out, it stays as it is.
        min_amount (decimal.Decimal | str | None | Unset): The smallest change worth an alert, in the alert's currency,
            in `usageUnit` for a condition on `usage`, or in percentage points for one on `grossMargin`. Only a condition
            that compares and has a threshold in percent takes one. Above 0, below 10^20 and with at most 8 decimal places.
            Null removes it. Left out, it stays as it is.
        connection_ids (list[str] | None | Unset): The connections whose cost counts, in place of the current ones. Null
            counts all of the workspace's. Left out, they stay as they are. From 1 to 100.
        filter_ (None | str | Unset): Which cost counts, as CQL such as `costs.provider = 'aws'` or as the cost filter
            document. Null removes it. Left out, it stays as it is.
        channel_ids (list[str] | Unset): The notification channels it is sent to, in place of the current ones. An empty
            list removes them all. Left out, they stay as they are. At most 20.
        evaluation_interval_minutes (int | Unset): How many minutes lie between two checks of the alert. Left out, it
            stays as it is. From 15 to 1440.
        condition (None | Unset | UpdateCostAlertConditionRequest): What a `cost` alert measures and when it is set off.
            Only the fields it names change. Refused for every other kind, which has null. Left out, it stays as it is.
        group_by (list[ReportGroupingRequest] | Unset): The dimension whose values are checked one by one, each setting
            the alert off on its own. Required for `anomaly`, and otherwise only for a condition on cost without
            `daysOfWeek` or a second filter. An empty list checks one figure, which `anomaly` refuses. Left out, it stays as
            it is. At most 1.
        severity (CostAlertSeverity | str | Unset): How urgent the alert is: `info`, `warning` or `critical`. Its
            messages and webhooks say so. Left out, it stays as it is.
        unit_cost (None | Unset | UpdateCostAlertUnitCostRequest): What the cost is divided by. Only the fields it names
            change. Required for a condition on `unitCost` or `grossMargin`, refused for every other alert, which has null.
            Left out, it stays as it is.
        include_unsettled_days (bool | Unset): Whether yesterday and today are checked too, while their cost is still
            arriving, so a rise is told sooner. Only the cost that has arrived counts. Taken by `anomaly` and by a condition
            on `cost` whose direction is `increases` and that has no second filter. Left out, it stays as it is.
        notify_on_recovery (bool | Unset): Whether the notification channels are also told when it is over, at most once
            a day for the alert or for each value of its grouping. Left out, it stays as it is.
        consecutive_days (int | Unset): On how many days in a row the threshold has to be crossed before it sets the
            alert off. An `anomaly` alert takes only `1`. Left out, it stays as it is. From 1 to 6.
        min_spend (decimal.Decimal | str | None | Unset): The smallest cost worth an alert, in the alert's currency. The
            larger of the two costs compared has to reach it, for each value of the grouping on its own. Only a condition on
            `cost` that compares and has a threshold in percent takes one. Above 0, below 10^20 and with at most 8 decimal
            places. Null removes it. Left out, it stays as it is.
        new_value_days (int | None | Unset): After how many days without cost a value counts as new again, so that an
            `anomaly` alert tells of it. Every other kind refuses it. Null tells of none. Left out, it stays as it is. From
            7 to 90.
        cost_basis (CostBasis | str | None | Unset): Which cost the alert measures: `billed`, `effective`, `list` or
            `contracted`. Refused for `tagCoverage`, `anomaly` and a condition on `commitmentCoverage` or `usage`, which
            have null. Null measures `effective` again. Left out, it stays as it is.
        blocks (list[CostAlertMessageBlockRequest] | Unset): The breakdowns the message adds after its figures, in
            order: `topGroups` for the largest groups, and `changes` for what changed most, which only an alert that
            compares two windows takes. An empty list removes them. Left out, they stay as they are. At most 3.
        saved_filter_id (None | str | Unset): The saved filter the cost is read through, on top of the alert's own
            filter. A later change to the saved filter changes what the alert measures. Null removes it. Left out, it stays
            as it is.
        message_note (None | str | Unset): A note for the message the alert sends, on one line. Everyone who reads the
            channel sees it. Spaces around it are dropped, and an empty one is refused. Null removes it. Left out, it stays
            as it is. At most 300 characters.
        notify_user_id (None | str | Unset): The member the message names, and mentions in Slack when they linked their
            account. They have to be able to see the workspace. Null names nobody. Left out, it stays as it is.
        is_enabled (bool | Unset): Whether the alert is on. `false` pauses it, so it is not checked until it is resumed
            or `resumes_at` passes. Without `resumes_at` it also removes the end an earlier pause had. `true` resumes a
            paused alert and leaves any other as it is. Left out, it stays as it is.
        resumes_at (datetime.datetime | None | Unset): When the pause ends, after now and at most 7 days ahead. The
            first check after it resumes the alert. Refused unless the alert is paused already or by `is_enabled` in the
            same request. Null keeps a paused alert paused until it is resumed. Left out, it stays as it is.
        is_archived (bool | Unset): Whether the alert is archived. An archived alert keeps its firings, is never
            checked, and a list leaves it out unless asked for. `false` brings it back and resumes it, unless `is_enabled`
            is `false` as well. Left out, it stays as it is.
    """

    name: str | Unset = UNSET
    type_: CostAlertType | str | Unset = UNSET
    threshold: CostAlertThresholdRequest | Unset = UNSET
    min_amount: decimal.Decimal | str | None | Unset = UNSET
    connection_ids: list[str] | None | Unset = UNSET
    filter_: None | str | Unset = UNSET
    channel_ids: list[str] | Unset = UNSET
    evaluation_interval_minutes: int | Unset = UNSET
    condition: None | Unset | UpdateCostAlertConditionRequest = UNSET
    group_by: list[ReportGroupingRequest] | Unset = UNSET
    severity: CostAlertSeverity | str | Unset = UNSET
    unit_cost: None | Unset | UpdateCostAlertUnitCostRequest = UNSET
    include_unsettled_days: bool | Unset = UNSET
    notify_on_recovery: bool | Unset = UNSET
    consecutive_days: int | Unset = UNSET
    min_spend: decimal.Decimal | str | None | Unset = UNSET
    new_value_days: int | None | Unset = UNSET
    cost_basis: CostBasis | str | None | Unset = UNSET
    blocks: list[CostAlertMessageBlockRequest] | Unset = UNSET
    saved_filter_id: None | str | Unset = UNSET
    message_note: None | str | Unset = UNSET
    notify_user_id: None | str | Unset = UNSET
    is_enabled: bool | Unset = UNSET
    resumes_at: datetime.datetime | None | Unset = UNSET
    is_archived: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_cost_alert_condition_request import (
            UpdateCostAlertConditionRequest,
        )
        from ..models.update_cost_alert_unit_cost_request import (
            UpdateCostAlertUnitCostRequest,
        )

        name = self.name

        type_ = self.type_

        threshold: dict[str, Any] | Unset = UNSET
        if not isinstance(self.threshold, Unset):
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

        channel_ids: list[str] | Unset = UNSET
        if not isinstance(self.channel_ids, Unset):
            channel_ids = self.channel_ids

        evaluation_interval_minutes = self.evaluation_interval_minutes

        condition: dict[str, Any] | None | Unset
        if isinstance(self.condition, Unset):
            condition = UNSET
        elif isinstance(self.condition, (UpdateCostAlertConditionRequest, Mapping)):
            condition = sent_object("condition", self.condition)

        else:
            condition = self.condition

        group_by: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.group_by, Unset):
            group_by = []
            for group_by_item_data in self.group_by:
                group_by_item = sent_object("group_by_item_data", group_by_item_data)

                group_by.append(group_by_item)

        severity = self.severity

        unit_cost: dict[str, Any] | None | Unset
        if isinstance(self.unit_cost, Unset):
            unit_cost = UNSET
        elif isinstance(self.unit_cost, (UpdateCostAlertUnitCostRequest, Mapping)):
            unit_cost = sent_object("unit_cost", self.unit_cost)

        else:
            unit_cost = self.unit_cost

        include_unsettled_days = self.include_unsettled_days

        notify_on_recovery = self.notify_on_recovery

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

        cost_basis: None | str | Unset
        if isinstance(self.cost_basis, Unset):
            cost_basis = UNSET
        else:
            cost_basis = self.cost_basis

        blocks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.blocks, Unset):
            blocks = []
            for blocks_item_data in self.blocks:
                blocks_item = sent_object("blocks_item_data", blocks_item_data)

                blocks.append(blocks_item)

        saved_filter_id: None | str | Unset
        if isinstance(self.saved_filter_id, Unset):
            saved_filter_id = UNSET
        else:
            saved_filter_id = self.saved_filter_id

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

        is_enabled = self.is_enabled

        resumes_at: None | str | Unset
        if isinstance(self.resumes_at, Unset):
            resumes_at = UNSET
        elif isinstance(self.resumes_at, datetime.datetime):
            resumes_at = sent_instant("resumes_at", self.resumes_at)

        else:
            resumes_at = self.resumes_at

        is_archived = self.is_archived

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if type_ is not UNSET:
            field_dict["type"] = type_
        if threshold is not UNSET:
            field_dict["threshold"] = threshold
        if min_amount is not UNSET:
            field_dict["minAmount"] = min_amount
        if connection_ids is not UNSET:
            field_dict["connectionIds"] = connection_ids
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if channel_ids is not UNSET:
            field_dict["channelIds"] = channel_ids
        if evaluation_interval_minutes is not UNSET:
            field_dict["evaluationIntervalMinutes"] = evaluation_interval_minutes
        if condition is not UNSET:
            field_dict["condition"] = condition
        if group_by is not UNSET:
            field_dict["groupBy"] = group_by
        if severity is not UNSET:
            field_dict["severity"] = severity
        if unit_cost is not UNSET:
            field_dict["unitCost"] = unit_cost
        if include_unsettled_days is not UNSET:
            field_dict["includeUnsettledDays"] = include_unsettled_days
        if notify_on_recovery is not UNSET:
            field_dict["notifyOnRecovery"] = notify_on_recovery
        if consecutive_days is not UNSET:
            field_dict["consecutiveDays"] = consecutive_days
        if min_spend is not UNSET:
            field_dict["minSpend"] = min_spend
        if new_value_days is not UNSET:
            field_dict["newValueDays"] = new_value_days
        if cost_basis is not UNSET:
            field_dict["costBasis"] = cost_basis
        if blocks is not UNSET:
            field_dict["blocks"] = blocks
        if saved_filter_id is not UNSET:
            field_dict["savedFilterId"] = saved_filter_id
        if message_note is not UNSET:
            field_dict["messageNote"] = message_note
        if notify_user_id is not UNSET:
            field_dict["notifyUserId"] = notify_user_id
        if is_enabled is not UNSET:
            field_dict["isEnabled"] = is_enabled
        if resumes_at is not UNSET:
            field_dict["resumesAt"] = resumes_at
        if is_archived is not UNSET:
            field_dict["isArchived"] = is_archived

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_alert_message_block_request import (
            CostAlertMessageBlockRequest,
        )
        from ..models.cost_alert_threshold_request import CostAlertThresholdRequest
        from ..models.report_grouping_request import ReportGroupingRequest
        from ..models.update_cost_alert_condition_request import (
            UpdateCostAlertConditionRequest,
        )
        from ..models.update_cost_alert_unit_cost_request import (
            UpdateCostAlertUnitCostRequest,
        )

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        type_ = d.pop("type", UNSET)

        _threshold = d.pop("threshold", UNSET)
        threshold: CostAlertThresholdRequest | Unset
        if isinstance(_threshold, Unset):
            threshold = UNSET
        else:
            threshold = CostAlertThresholdRequest.from_dict(_threshold)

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

        channel_ids = cast(list[str], d.pop("channelIds", UNSET))

        evaluation_interval_minutes = d.pop("evaluationIntervalMinutes", UNSET)

        def _parse_condition(
            data: object,
        ) -> None | Unset | UpdateCostAlertConditionRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                condition_type_0 = UpdateCostAlertConditionRequest.from_dict(data)

                return condition_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateCostAlertConditionRequest, data)

        condition = _parse_condition(d.pop("condition", UNSET))

        _group_by = d.pop("groupBy", UNSET)
        group_by: list[ReportGroupingRequest] | Unset = UNSET
        if _group_by is not UNSET:
            group_by = []
            for group_by_item_data in _group_by:
                group_by_item = ReportGroupingRequest.from_dict(group_by_item_data)

                group_by.append(group_by_item)

        severity = d.pop("severity", UNSET)

        def _parse_unit_cost(
            data: object,
        ) -> None | Unset | UpdateCostAlertUnitCostRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                unit_cost_type_0 = UpdateCostAlertUnitCostRequest.from_dict(data)

                return unit_cost_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateCostAlertUnitCostRequest, data)

        unit_cost = _parse_unit_cost(d.pop("unitCost", UNSET))

        include_unsettled_days = d.pop("includeUnsettledDays", UNSET)

        notify_on_recovery = d.pop("notifyOnRecovery", UNSET)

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

        def _parse_cost_basis(data: object) -> CostBasis | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(CostBasis | str | None | Unset, data)

        cost_basis = _parse_cost_basis(d.pop("costBasis", UNSET))

        _blocks = d.pop("blocks", UNSET)
        blocks: list[CostAlertMessageBlockRequest] | Unset = UNSET
        if _blocks is not UNSET:
            blocks = []
            for blocks_item_data in _blocks:
                blocks_item = CostAlertMessageBlockRequest.from_dict(blocks_item_data)

                blocks.append(blocks_item)

        def _parse_saved_filter_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        saved_filter_id = _parse_saved_filter_id(d.pop("savedFilterId", UNSET))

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

        is_enabled = d.pop("isEnabled", UNSET)

        def _parse_resumes_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resumes_at_type_0 = datetime.datetime.fromisoformat(data)

                return resumes_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        resumes_at = _parse_resumes_at(d.pop("resumesAt", UNSET))

        is_archived = d.pop("isArchived", UNSET)

        update_cost_alert_request = cls(
            name=name,
            type_=type_,
            threshold=threshold,
            min_amount=min_amount,
            connection_ids=connection_ids,
            filter_=filter_,
            channel_ids=channel_ids,
            evaluation_interval_minutes=evaluation_interval_minutes,
            condition=condition,
            group_by=group_by,
            severity=severity,
            unit_cost=unit_cost,
            include_unsettled_days=include_unsettled_days,
            notify_on_recovery=notify_on_recovery,
            consecutive_days=consecutive_days,
            min_spend=min_spend,
            new_value_days=new_value_days,
            cost_basis=cost_basis,
            blocks=blocks,
            saved_filter_id=saved_filter_id,
            message_note=message_note,
            notify_user_id=notify_user_id,
            is_enabled=is_enabled,
            resumes_at=resumes_at,
            is_archived=is_archived,
        )

        return update_cost_alert_request
