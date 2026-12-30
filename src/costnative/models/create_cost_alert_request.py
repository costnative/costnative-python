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
    from ..models.cost_alert_condition_request import CostAlertConditionRequest
    from ..models.cost_alert_message_block_request import CostAlertMessageBlockRequest
    from ..models.cost_alert_threshold_request import CostAlertThresholdRequest
    from ..models.cost_alert_unit_cost_request import CostAlertUnitCostRequest
    from ..models.report_grouping_request import ReportGroupingRequest


T = TypeVar("T", bound="CreateCostAlertRequest")


@_attrs_define
class CreateCostAlertRequest:
    """
    Attributes:
        workspace_id (str): The workspace to create the cost alert in.
        name (str): The cost alert's name. At most 255 characters.
        type_ (CostAlertType | str): What the alert watches: `cost`, the figure `condition` describes, `tagCoverage`,
            the workspace's tag coverage falling under a percent, or `anomaly`, a day out of a value's usual pattern.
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
        channel_ids (list[str] | None | Unset): The notification channels it is sent to. Left out, there are none. At
            most 20.
        evaluation_interval_minutes (int | Unset): How many minutes lie between two checks of the alert. Left out, it is
            `60`. From 15 to 1440. Default: 60.
        condition (CostAlertConditionRequest | None | Unset): What a `cost` alert measures and when it is set off.
            Required for that kind, refused for the others.
        group_by (list[ReportGroupingRequest] | None | Unset): The dimension whose values are checked one by one, each
            setting the alert off on its own. Required for `anomaly`, and otherwise only for a condition on cost without
            `daysOfWeek` or a second filter. Left out or empty, one figure is checked. At most 1.
        severity (CostAlertSeverity | str | Unset): How urgent the alert is: `info`, `warning` or `critical`. Its
            messages and webhooks say so. Left out, it is `warning`. Default: 'warning'.
        unit_cost (CostAlertUnitCostRequest | None | Unset): What the cost is divided by. Required for a condition on
            `unitCost` or `grossMargin`, refused for every other alert.
        include_unsettled_days (bool | Unset): Whether yesterday and today are checked too, while their cost is still
            arriving, so a rise is told sooner. Only the cost that has arrived counts. Taken by `anomaly` and by a condition
            on `cost` whose direction is `increases` and that has no second filter. Left out, it is `false`. Default: False.
        notify_on_recovery (bool | Unset): Whether the notification channels are also told when it is over, at most once
            a day for the alert or for each value of its grouping. Left out, it is `false`. Default: False.
        consecutive_days (int | Unset): On how many days in a row the threshold has to be crossed before it sets the
            alert off. An `anomaly` alert takes only `1`. Left out, it is `1`. From 1 to 6. Default: 1.
        min_spend (decimal.Decimal | str | None | Unset): The smallest cost worth an alert, in the alert's currency. The
            larger of the two costs compared has to reach it, for each value of the grouping on its own. Only a condition on
            `cost` that compares and has a threshold in percent takes one. Above 0, below 10^20 and with at most 8 decimal
            places. Left out, every cost counts.
        new_value_days (int | None | Unset): After how many days without cost a value counts as new again, so that an
            `anomaly` alert tells of it. Every other kind refuses it. Left out, new values are not told. From 7 to 90.
        cost_basis (CostBasis | str | None | Unset): Which cost the alert measures: `billed`, `effective`, `list` or
            `contracted`. Refused for `tagCoverage`, `anomaly` and a condition on `commitmentCoverage` or `usage`. Left out,
            it is `effective`.
        blocks (list[CostAlertMessageBlockRequest] | None | Unset): The breakdowns the message adds after its figures,
            in order: `topGroups` for the largest groups, and `changes` for what changed most, which only an alert that
            compares two windows takes. Left out, there are none. At most 3.
        saved_filter_id (None | str | Unset): The saved filter the cost is read through, on top of the alert's own
            filter. A later change to the saved filter changes what the alert measures. Left out, there is none.
        message_note (None | str | Unset): A note for the message the alert sends, on one line. Everyone who reads the
            channel sees it. Spaces around it are dropped, and an empty one is refused. Left out, there is none. At most 300
            characters.
        notify_user_id (None | str | Unset): The member the message names, and mentions in Slack when they linked their
            account. They have to be able to see the workspace. Left out, it names nobody.
        is_enabled (bool | Unset): Whether the alert is on. With `false` it starts paused and is not checked until it is
            resumed. Left out, it is `true`. Default: True.
        resumes_at (datetime.datetime | None | Unset): When the pause ends, after now and at most 7 days ahead. The
            first check after it resumes the alert. Refused unless `is_enabled` is `false`. Left out, the pause lasts until
            the alert is resumed.
        is_archived (bool | Unset): Whether the alert starts archived. An archived alert is never checked, and a list
            leaves it out unless asked for. Left out, it is `false`. Default: False.
    """

    workspace_id: str
    name: str
    type_: CostAlertType | str
    threshold: CostAlertThresholdRequest
    min_amount: decimal.Decimal | str | None | Unset = UNSET
    connection_ids: list[str] | None | Unset = UNSET
    filter_: None | str | Unset = UNSET
    channel_ids: list[str] | None | Unset = UNSET
    evaluation_interval_minutes: int | Unset = 60
    condition: CostAlertConditionRequest | None | Unset = UNSET
    group_by: list[ReportGroupingRequest] | None | Unset = UNSET
    severity: CostAlertSeverity | str | Unset = "warning"
    unit_cost: CostAlertUnitCostRequest | None | Unset = UNSET
    include_unsettled_days: bool | Unset = False
    notify_on_recovery: bool | Unset = False
    consecutive_days: int | Unset = 1
    min_spend: decimal.Decimal | str | None | Unset = UNSET
    new_value_days: int | None | Unset = UNSET
    cost_basis: CostBasis | str | None | Unset = UNSET
    blocks: list[CostAlertMessageBlockRequest] | None | Unset = UNSET
    saved_filter_id: None | str | Unset = UNSET
    message_note: None | str | Unset = UNSET
    notify_user_id: None | str | Unset = UNSET
    is_enabled: bool | Unset = True
    resumes_at: datetime.datetime | None | Unset = UNSET
    is_archived: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        from ..models.cost_alert_condition_request import CostAlertConditionRequest
        from ..models.cost_alert_unit_cost_request import CostAlertUnitCostRequest

        workspace_id = self.workspace_id

        name = self.name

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

        channel_ids: list[str] | None | Unset
        if isinstance(self.channel_ids, Unset):
            channel_ids = UNSET
        elif isinstance(self.channel_ids, list):
            channel_ids = self.channel_ids

        else:
            channel_ids = self.channel_ids

        evaluation_interval_minutes = self.evaluation_interval_minutes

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

        severity = self.severity

        unit_cost: dict[str, Any] | None | Unset
        if isinstance(self.unit_cost, Unset):
            unit_cost = UNSET
        elif isinstance(self.unit_cost, (CostAlertUnitCostRequest, Mapping)):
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

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "name": name,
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
        from ..models.cost_alert_condition_request import CostAlertConditionRequest
        from ..models.cost_alert_message_block_request import (
            CostAlertMessageBlockRequest,
        )
        from ..models.cost_alert_threshold_request import CostAlertThresholdRequest
        from ..models.cost_alert_unit_cost_request import CostAlertUnitCostRequest
        from ..models.report_grouping_request import ReportGroupingRequest

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        name = d.pop("name")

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

        def _parse_channel_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                channel_ids_type_0 = cast(list[str], data)

                return channel_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        channel_ids = _parse_channel_ids(d.pop("channelIds", UNSET))

        evaluation_interval_minutes = d.pop("evaluationIntervalMinutes", UNSET)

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

        severity = d.pop("severity", UNSET)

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

        create_cost_alert_request = cls(
            workspace_id=workspace_id,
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

        return create_cost_alert_request
