from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object
from ..models.collection_pause_reason import CollectionPauseReason
from ..models.plan_code import PlanCode
from ..models.plan_feature import PlanFeature
from ..models.plan_limit import PlanLimit
from ..models.subscription_status import SubscriptionStatus

if TYPE_CHECKING:
    from ..models.plan import Plan


T = TypeVar("T", bound="OrganizationPlan")


@_attrs_define
class OrganizationPlan:
    """
    Attributes:
        plan_code (PlanCode | str): The organization's plan: `free`, `pro`, `business`, `scale` or `custom`.
        plan_name (str): The plan's name.
        status (SubscriptionStatus | str): Where the subscription stands: `free`, `active`, `pastDue` or `canceled`.
        currency (str): The currency of the amounts, as an ISO 4217 code such as `EUR`.
        spend_ceiling (None | str): The tracked spend a month the plan covers. Null when it has no limit.
        history_days (int | None): How many days back cost can be read. Null when there is no limit.
        max_connections (int | None): How many connections the organization can have. Null when there is no limit.
        max_allocation_rules (int | None): How many allocation rules the organization can have. Null when there is no
            limit.
        max_backfill_months (int | None): How many months back a new connection's cost can be collected. Null when there
            is no limit.
        max_records_per_month (int | None): How many cost records can be imported a month. Null when there is no limit.
        max_bytes_per_month (int | None): How much cost data can be imported a month, in bytes. Null when there is no
            limit.
        features (list[PlanFeature | str]): What the organization can use beyond the basics, by names such as
            `slackChannel`.
        overridden_limits (list[PlanLimit | str]): The limits agreed for this organization that differ from its plan's,
            by names such as `historyDays`.
        is_collection_paused (bool): Whether the collection of new cost is paused.
        collection_pause_reason (CollectionPauseReason | str | None): What paused collection: `costnative` for
            Costnative, `unpaid` for an unpaid invoice, or `trackedSpendAbovePlan` for tracked spend above what the Free
            plan covers. Null when it is not paused.
        collection_pause_message (None | str): Why collection is paused, for a person to read. Null when it is not, and
            when no reason was given.
        spend_plan_code (None | PlanCode | str): The plan that the organization's tracked spend calls for. Null until it
            was measured.
        current_period_start_date (datetime.date): The first day of the current billing period.
        current_period_end_date (datetime.date): The last day of the current billing period, itself included.
        plans (list[Plan]): The plans to compare with, the organization's own included.
    """

    plan_code: PlanCode | str
    plan_name: str
    status: SubscriptionStatus | str
    currency: str
    spend_ceiling: None | str
    history_days: int | None
    max_connections: int | None
    max_allocation_rules: int | None
    max_backfill_months: int | None
    max_records_per_month: int | None
    max_bytes_per_month: int | None
    features: list[PlanFeature | str]
    overridden_limits: list[PlanLimit | str]
    is_collection_paused: bool
    collection_pause_reason: CollectionPauseReason | str | None
    collection_pause_message: None | str
    spend_plan_code: None | PlanCode | str
    current_period_start_date: datetime.date
    current_period_end_date: datetime.date
    plans: list[Plan]

    def to_dict(self) -> dict[str, Any]:
        plan_code = self.plan_code

        plan_name = self.plan_name

        status = self.status

        currency = self.currency

        spend_ceiling: None | str
        spend_ceiling = self.spend_ceiling

        history_days: int | None
        history_days = self.history_days

        max_connections: int | None
        max_connections = self.max_connections

        max_allocation_rules: int | None
        max_allocation_rules = self.max_allocation_rules

        max_backfill_months: int | None
        max_backfill_months = self.max_backfill_months

        max_records_per_month: int | None
        max_records_per_month = self.max_records_per_month

        max_bytes_per_month: int | None
        max_bytes_per_month = self.max_bytes_per_month

        features = self.features

        overridden_limits = self.overridden_limits

        is_collection_paused = self.is_collection_paused

        collection_pause_reason: None | str
        collection_pause_reason = self.collection_pause_reason

        collection_pause_message: None | str
        collection_pause_message = self.collection_pause_message

        spend_plan_code: None | str
        spend_plan_code = self.spend_plan_code

        current_period_start_date = sent_day(
            "current_period_start_date", self.current_period_start_date
        )

        current_period_end_date = sent_day(
            "current_period_end_date", self.current_period_end_date
        )

        plans = []
        for plans_item_data in self.plans:
            plans_item = sent_object("plans_item_data", plans_item_data)

            plans.append(plans_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "planCode": plan_code,
                "planName": plan_name,
                "status": status,
                "currency": currency,
                "spendCeiling": spend_ceiling,
                "historyDays": history_days,
                "maxConnections": max_connections,
                "maxAllocationRules": max_allocation_rules,
                "maxBackfillMonths": max_backfill_months,
                "maxRecordsPerMonth": max_records_per_month,
                "maxBytesPerMonth": max_bytes_per_month,
                "features": features,
                "overriddenLimits": overridden_limits,
                "isCollectionPaused": is_collection_paused,
                "collectionPauseReason": collection_pause_reason,
                "collectionPauseMessage": collection_pause_message,
                "spendPlanCode": spend_plan_code,
                "currentPeriodStartDate": current_period_start_date,
                "currentPeriodEndDate": current_period_end_date,
                "plans": plans,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.plan import Plan

        d = dict(src_dict)
        plan_code = d.pop("planCode")

        plan_name = d.pop("planName")

        status = d.pop("status")

        currency = d.pop("currency")

        def _parse_spend_ceiling(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        spend_ceiling = _parse_spend_ceiling(d.pop("spendCeiling"))

        def _parse_history_days(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        history_days = _parse_history_days(d.pop("historyDays"))

        def _parse_max_connections(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        max_connections = _parse_max_connections(d.pop("maxConnections"))

        def _parse_max_allocation_rules(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        max_allocation_rules = _parse_max_allocation_rules(d.pop("maxAllocationRules"))

        def _parse_max_backfill_months(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        max_backfill_months = _parse_max_backfill_months(d.pop("maxBackfillMonths"))

        def _parse_max_records_per_month(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        max_records_per_month = _parse_max_records_per_month(
            d.pop("maxRecordsPerMonth")
        )

        def _parse_max_bytes_per_month(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        max_bytes_per_month = _parse_max_bytes_per_month(d.pop("maxBytesPerMonth"))

        features = cast(list[PlanFeature | str], d.pop("features"))

        overridden_limits = cast(list[PlanLimit | str], d.pop("overriddenLimits"))

        is_collection_paused = d.pop("isCollectionPaused")

        def _parse_collection_pause_reason(
            data: object,
        ) -> CollectionPauseReason | str | None:
            if data is None:
                return data
            return cast(CollectionPauseReason | str | None, data)

        collection_pause_reason = _parse_collection_pause_reason(
            d.pop("collectionPauseReason")
        )

        def _parse_collection_pause_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        collection_pause_message = _parse_collection_pause_message(
            d.pop("collectionPauseMessage")
        )

        def _parse_spend_plan_code(data: object) -> None | PlanCode | str:
            if data is None:
                return data
            return cast(None | PlanCode | str, data)

        spend_plan_code = _parse_spend_plan_code(d.pop("spendPlanCode"))

        current_period_start_date = datetime.date.fromisoformat(
            d.pop("currentPeriodStartDate")
        )

        current_period_end_date = datetime.date.fromisoformat(
            d.pop("currentPeriodEndDate")
        )

        plans = []
        _plans = d.pop("plans")
        for plans_item_data in _plans:
            plans_item = Plan.from_dict(plans_item_data)

            plans.append(plans_item)

        organization_plan = cls(
            plan_code=plan_code,
            plan_name=plan_name,
            status=status,
            currency=currency,
            spend_ceiling=spend_ceiling,
            history_days=history_days,
            max_connections=max_connections,
            max_allocation_rules=max_allocation_rules,
            max_backfill_months=max_backfill_months,
            max_records_per_month=max_records_per_month,
            max_bytes_per_month=max_bytes_per_month,
            features=features,
            overridden_limits=overridden_limits,
            is_collection_paused=is_collection_paused,
            collection_pause_reason=collection_pause_reason,
            collection_pause_message=collection_pause_message,
            spend_plan_code=spend_plan_code,
            current_period_start_date=current_period_start_date,
            current_period_end_date=current_period_end_date,
            plans=plans,
        )

        return organization_plan
