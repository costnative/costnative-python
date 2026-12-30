from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_instant, sent_object
from ..models.cost_alert_not_evaluated_reason import CostAlertNotEvaluatedReason
from ..models.cost_alert_severity import CostAlertSeverity
from ..models.cost_alert_status import CostAlertStatus
from ..models.cost_alert_type import CostAlertType
from ..models.cost_basis import CostBasis

if TYPE_CHECKING:
    from ..models.cost_alert_condition import CostAlertCondition
    from ..models.cost_alert_message_block import CostAlertMessageBlock
    from ..models.cost_alert_threshold import CostAlertThreshold
    from ..models.cost_alert_unit_cost import CostAlertUnitCost
    from ..models.report_grouping import ReportGrouping


T = TypeVar("T", bound="CostAlert")


@_attrs_define
class CostAlert:
    """
    Attributes:
        id (str): The cost alert's ID.
        workspace_id (str): The workspace the cost alert is in.
        name (str): The cost alert's name.
        is_restricted (bool): Whether only those the cost alert is shared with, the organization's Owners and its
            service tokens can open it.
        connection_ids (list[str] | None): The connections whose cost counts. Null when all of the workspace's do.
        filter_ (None | str): Which cost counts, as the cost filter document. Null when all of the workspace's cost
            does.
        type_ (CostAlertType | str): What the alert watches: `cost`, the figure `condition` describes, `tagCoverage`,
            the workspace's tag coverage falling under a percent, or `anomaly`, a day out of a value's usual pattern.
        threshold (CostAlertThreshold): The figure that sets the alert off. One of its fields has a value.
        currency (str): The currency of the alert's amounts, as an ISO 4217 code: the one the workspace showed when the
            alert was created.
        min_amount (None | str): The smallest change worth an alert, in `currency`, in `usageUnit` for a condition on
            `usage`, or in percentage points for one on `grossMargin`. Null when every change counts.
        channel_ids (list[str]): The notification channels it is sent to.
        evaluation_interval_minutes (int): How many minutes lie between two checks of the alert.
        last_evaluated_at (datetime.datetime | None): When the alert was last checked. Null before the first check.
        not_evaluated_reason (CostAlertNotEvaluatedReason | str | None): Why the last check could not measure the alert:
            `tooManyRows`, `scopeUnresolved` when its filter or grouping names something that is gone, `filterTooLarge`,
            `metricHasNoValue`, `metricDeleted`, `currencyNotConvertible`, `noEligibleCost`, `historyTooShort`, or
            `noUsageInUnit` when nothing it reads has had its `usageUnit` in the last 90 days. The alert cannot be set off
            meanwhile, except by the other groups of an alert whose reason is about one group. With `newValuesNotRead` only
            new values are missed. Null when the check succeeded, and when the token may not read costs (`viewCosts`).
        status (CostAlertStatus | str): Where the alert stands: `armed`, `firing` while its threshold is crossed, or
            `paused`. A change to an alert answers `withheld` in place of the first two when the token may not read costs
            (`viewCosts`).
        is_enabled (bool): Whether the alert is on. `false` while it is paused, whether or not the token may read costs.
        resumes_at (datetime.datetime | None): When the pause ends. The first check after it resumes the alert. Null
            when the alert is not paused, and when it is paused until it is resumed.
        created_at (datetime.datetime): When the cost alert was created.
        updated_at (datetime.datetime | None): When the cost alert last changed, which a check can do too. Null before
            the first change, and when the token may not read costs (`viewCosts`).
        unit_cost (CostAlertUnitCost | None): What the cost is divided by. Null when the alert divides by nothing.
        saved_filter_id (None | str): The saved filter the cost is read through, on top of the alert's own filter. Null
            when there is none.
        condition (CostAlertCondition | None): What a `cost` alert measures and when it is set off. Null for every other
            kind.
        group_by (list[ReportGrouping]): The dimension whose values are checked one by one, each setting the alert off
            on its own. Holds one at most, and is empty when one figure is checked.
        severity (CostAlertSeverity | str): How urgent the alert is: `info`, `warning` or `critical`.
        is_archived (bool): Whether the alert is archived.
        archived_at (datetime.datetime | None): When the alert was archived. An archived alert is never checked, and a
            list leaves it out unless asked for. Null when it is not archived.
        cost_basis (CostBasis | str | None): Which cost the alert measures: `billed`, `effective`, `list` or
            `contracted`. Null for `tagCoverage`, `anomaly` and a condition on `commitmentCoverage` or `usage`, which take
            none.
        blocks (list[CostAlertMessageBlock]): The breakdowns the message adds after its figures, in order. Empty when
            there are none.
        include_unsettled_days (bool): Whether yesterday and today are checked too, while their cost is still arriving.
        notify_on_recovery (bool): Whether the notification channels are also told when it is over.
        consecutive_days (int): On how many days in a row the threshold has to be crossed before it sets the alert off.
        min_spend (None | str): The smallest cost worth an alert, in `currency`. The larger of the two costs compared
            has to reach it. Null when every cost counts.
        new_value_days (int | None): After how many days without cost a value counts as new again, so that an `anomaly`
            alert tells of it. Null when new values are not told.
        message_note (None | str): The note in the message the alert sends. Null when there is none.
        notify_user_id (None | str): The member the message names. Null when it names nobody.
    """

    id: str
    workspace_id: str
    name: str
    is_restricted: bool
    connection_ids: list[str] | None
    filter_: None | str
    type_: CostAlertType | str
    threshold: CostAlertThreshold
    currency: str
    min_amount: None | str
    channel_ids: list[str]
    evaluation_interval_minutes: int
    last_evaluated_at: datetime.datetime | None
    not_evaluated_reason: CostAlertNotEvaluatedReason | str | None
    status: CostAlertStatus | str
    is_enabled: bool
    resumes_at: datetime.datetime | None
    created_at: datetime.datetime
    updated_at: datetime.datetime | None
    unit_cost: CostAlertUnitCost | None
    saved_filter_id: None | str
    condition: CostAlertCondition | None
    group_by: list[ReportGrouping]
    severity: CostAlertSeverity | str
    is_archived: bool
    archived_at: datetime.datetime | None
    cost_basis: CostBasis | str | None
    blocks: list[CostAlertMessageBlock]
    include_unsettled_days: bool
    notify_on_recovery: bool
    consecutive_days: int
    min_spend: None | str
    new_value_days: int | None
    message_note: None | str
    notify_user_id: None | str

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        from ..models.cost_alert_condition import CostAlertCondition
        from ..models.cost_alert_unit_cost import CostAlertUnitCost

        id = self.id

        workspace_id = self.workspace_id

        name = self.name

        is_restricted = self.is_restricted

        connection_ids: list[str] | None
        if isinstance(self.connection_ids, list):
            connection_ids = self.connection_ids

        else:
            connection_ids = self.connection_ids

        filter_: None | str
        filter_ = self.filter_

        type_ = self.type_

        threshold = sent_object("threshold", self.threshold)

        currency = self.currency

        min_amount: None | str
        min_amount = self.min_amount

        channel_ids = self.channel_ids

        evaluation_interval_minutes = self.evaluation_interval_minutes

        last_evaluated_at: None | str
        if isinstance(self.last_evaluated_at, datetime.datetime):
            last_evaluated_at = sent_instant(
                "last_evaluated_at", self.last_evaluated_at
            )

        else:
            last_evaluated_at = self.last_evaluated_at

        not_evaluated_reason: None | str
        not_evaluated_reason = self.not_evaluated_reason

        status = self.status

        is_enabled = self.is_enabled

        resumes_at: None | str
        if isinstance(self.resumes_at, datetime.datetime):
            resumes_at = sent_instant("resumes_at", self.resumes_at)

        else:
            resumes_at = self.resumes_at

        created_at = sent_instant("created_at", self.created_at)

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = sent_instant("updated_at", self.updated_at)

        else:
            updated_at = self.updated_at

        unit_cost: dict[str, Any] | None
        if isinstance(self.unit_cost, (CostAlertUnitCost, Mapping)):
            unit_cost = sent_object("unit_cost", self.unit_cost)

        else:
            unit_cost = self.unit_cost

        saved_filter_id: None | str
        saved_filter_id = self.saved_filter_id

        condition: dict[str, Any] | None
        if isinstance(self.condition, (CostAlertCondition, Mapping)):
            condition = sent_object("condition", self.condition)

        else:
            condition = self.condition

        group_by = []
        for group_by_item_data in self.group_by:
            group_by_item = sent_object("group_by_item_data", group_by_item_data)

            group_by.append(group_by_item)

        severity = self.severity

        is_archived = self.is_archived

        archived_at: None | str
        if isinstance(self.archived_at, datetime.datetime):
            archived_at = sent_instant("archived_at", self.archived_at)

        else:
            archived_at = self.archived_at

        cost_basis: None | str
        cost_basis = self.cost_basis

        blocks = []
        for blocks_item_data in self.blocks:
            blocks_item = sent_object("blocks_item_data", blocks_item_data)

            blocks.append(blocks_item)

        include_unsettled_days = self.include_unsettled_days

        notify_on_recovery = self.notify_on_recovery

        consecutive_days = self.consecutive_days

        min_spend: None | str
        min_spend = self.min_spend

        new_value_days: int | None
        new_value_days = self.new_value_days

        message_note: None | str
        message_note = self.message_note

        notify_user_id: None | str
        notify_user_id = self.notify_user_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "workspaceId": workspace_id,
                "name": name,
                "isRestricted": is_restricted,
                "connectionIds": connection_ids,
                "filter": filter_,
                "type": type_,
                "threshold": threshold,
                "currency": currency,
                "minAmount": min_amount,
                "channelIds": channel_ids,
                "evaluationIntervalMinutes": evaluation_interval_minutes,
                "lastEvaluatedAt": last_evaluated_at,
                "notEvaluatedReason": not_evaluated_reason,
                "status": status,
                "isEnabled": is_enabled,
                "resumesAt": resumes_at,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "unitCost": unit_cost,
                "savedFilterId": saved_filter_id,
                "condition": condition,
                "groupBy": group_by,
                "severity": severity,
                "isArchived": is_archived,
                "archivedAt": archived_at,
                "costBasis": cost_basis,
                "blocks": blocks,
                "includeUnsettledDays": include_unsettled_days,
                "notifyOnRecovery": notify_on_recovery,
                "consecutiveDays": consecutive_days,
                "minSpend": min_spend,
                "newValueDays": new_value_days,
                "messageNote": message_note,
                "notifyUserId": notify_user_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_alert_condition import CostAlertCondition
        from ..models.cost_alert_message_block import CostAlertMessageBlock
        from ..models.cost_alert_threshold import CostAlertThreshold
        from ..models.cost_alert_unit_cost import CostAlertUnitCost
        from ..models.report_grouping import ReportGrouping

        d = dict(src_dict)
        id = d.pop("id")

        workspace_id = d.pop("workspaceId")

        name = d.pop("name")

        is_restricted = d.pop("isRestricted")

        def _parse_connection_ids(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                connection_ids_type_0 = cast(list[str], data)

                return connection_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        connection_ids = _parse_connection_ids(d.pop("connectionIds"))

        def _parse_filter_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        filter_ = _parse_filter_(d.pop("filter"))

        type_ = d.pop("type")

        threshold = CostAlertThreshold.from_dict(d.pop("threshold"))

        currency = d.pop("currency")

        def _parse_min_amount(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        min_amount = _parse_min_amount(d.pop("minAmount"))

        channel_ids = cast(list[str], d.pop("channelIds"))

        evaluation_interval_minutes = d.pop("evaluationIntervalMinutes")

        def _parse_last_evaluated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_evaluated_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_evaluated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_evaluated_at = _parse_last_evaluated_at(d.pop("lastEvaluatedAt"))

        def _parse_not_evaluated_reason(
            data: object,
        ) -> CostAlertNotEvaluatedReason | str | None:
            if data is None:
                return data
            return cast(CostAlertNotEvaluatedReason | str | None, data)

        not_evaluated_reason = _parse_not_evaluated_reason(d.pop("notEvaluatedReason"))

        status = d.pop("status")

        is_enabled = d.pop("isEnabled")

        def _parse_resumes_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resumes_at_type_0 = datetime.datetime.fromisoformat(data)

                return resumes_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        resumes_at = _parse_resumes_at(d.pop("resumesAt"))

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

        def _parse_unit_cost(data: object) -> CostAlertUnitCost | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                unit_cost_type_0 = CostAlertUnitCost.from_dict(data)

                return unit_cost_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostAlertUnitCost | None, data)

        unit_cost = _parse_unit_cost(d.pop("unitCost"))

        def _parse_saved_filter_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        saved_filter_id = _parse_saved_filter_id(d.pop("savedFilterId"))

        def _parse_condition(data: object) -> CostAlertCondition | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                condition_type_0 = CostAlertCondition.from_dict(data)

                return condition_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostAlertCondition | None, data)

        condition = _parse_condition(d.pop("condition"))

        group_by = []
        _group_by = d.pop("groupBy")
        for group_by_item_data in _group_by:
            group_by_item = ReportGrouping.from_dict(group_by_item_data)

            group_by.append(group_by_item)

        severity = d.pop("severity")

        is_archived = d.pop("isArchived")

        def _parse_archived_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                archived_at_type_0 = datetime.datetime.fromisoformat(data)

                return archived_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        archived_at = _parse_archived_at(d.pop("archivedAt"))

        def _parse_cost_basis(data: object) -> CostBasis | str | None:
            if data is None:
                return data
            return cast(CostBasis | str | None, data)

        cost_basis = _parse_cost_basis(d.pop("costBasis"))

        blocks = []
        _blocks = d.pop("blocks")
        for blocks_item_data in _blocks:
            blocks_item = CostAlertMessageBlock.from_dict(blocks_item_data)

            blocks.append(blocks_item)

        include_unsettled_days = d.pop("includeUnsettledDays")

        notify_on_recovery = d.pop("notifyOnRecovery")

        consecutive_days = d.pop("consecutiveDays")

        def _parse_min_spend(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        min_spend = _parse_min_spend(d.pop("minSpend"))

        def _parse_new_value_days(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        new_value_days = _parse_new_value_days(d.pop("newValueDays"))

        def _parse_message_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        message_note = _parse_message_note(d.pop("messageNote"))

        def _parse_notify_user_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        notify_user_id = _parse_notify_user_id(d.pop("notifyUserId"))

        cost_alert = cls(
            id=id,
            workspace_id=workspace_id,
            name=name,
            is_restricted=is_restricted,
            connection_ids=connection_ids,
            filter_=filter_,
            type_=type_,
            threshold=threshold,
            currency=currency,
            min_amount=min_amount,
            channel_ids=channel_ids,
            evaluation_interval_minutes=evaluation_interval_minutes,
            last_evaluated_at=last_evaluated_at,
            not_evaluated_reason=not_evaluated_reason,
            status=status,
            is_enabled=is_enabled,
            resumes_at=resumes_at,
            created_at=created_at,
            updated_at=updated_at,
            unit_cost=unit_cost,
            saved_filter_id=saved_filter_id,
            condition=condition,
            group_by=group_by,
            severity=severity,
            is_archived=is_archived,
            archived_at=archived_at,
            cost_basis=cost_basis,
            blocks=blocks,
            include_unsettled_days=include_unsettled_days,
            notify_on_recovery=notify_on_recovery,
            consecutive_days=consecutive_days,
            min_spend=min_spend,
            new_value_days=new_value_days,
            message_note=message_note,
            notify_user_id=notify_user_id,
        )

        return cost_alert
