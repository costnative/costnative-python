from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object

if TYPE_CHECKING:
    from ..models.cost_alert_preview_day import CostAlertPreviewDay
    from ..models.cost_alert_preview_group import CostAlertPreviewGroup
    from ..models.cost_alert_preview_message import CostAlertPreviewMessage
    from ..models.provider_unstated_cost import ProviderUnstatedCost


T = TypeVar("T", bound="CostAlertPreview")


@_attrs_define
class CostAlertPreview:
    """
    Attributes:
        currency (str): The currency of the amounts, as an ISO 4217 code such as `EUR`. It is the workspace's, which a
            new alert takes. For an alert on `usage`, the values of the days are quantities of its `usageUnit`, not money.
        start_date (datetime.date): The first day replayed.
        end_date (datetime.date): The last day replayed, which is the last day whose cost has settled.
        fired_day_count (int): On how many days the threshold was crossed, whether or not a message would have been
            sent.
        notification_count (int): How many times the alert would have been sent. It is sent once each time the threshold
            is crossed anew.
        days (list[CostAlertPreviewDay]): The days replayed, oldest first.
        groups (list[CostAlertPreviewGroup]): The values of the grouping that were replayed, largest first. Empty when
            the alert checks one figure. At most 8.
        has_groups_left_out (bool): Whether the grouping has more values than `groups` lists. The preview leaves them
            out, but the alert itself checks them.
        message (CostAlertPreviewMessage | None): The message the alert would have sent on the day asked for. Null when
            it would have sent none.
        providers_without_cost_basis (list[ProviderUnstatedCost]): The providers whose bills state no list or contracted
            cost, each with the effective cost that is left out for it. Empty for `billed` and `effective`.
    """

    currency: str
    start_date: datetime.date
    end_date: datetime.date
    fired_day_count: int
    notification_count: int
    days: list[CostAlertPreviewDay]
    groups: list[CostAlertPreviewGroup]
    has_groups_left_out: bool
    message: CostAlertPreviewMessage | None
    providers_without_cost_basis: list[ProviderUnstatedCost]

    def to_dict(self) -> dict[str, Any]:
        from ..models.cost_alert_preview_message import CostAlertPreviewMessage

        currency = self.currency

        start_date = sent_day("start_date", self.start_date)

        end_date = sent_day("end_date", self.end_date)

        fired_day_count = self.fired_day_count

        notification_count = self.notification_count

        days = []
        for days_item_data in self.days:
            days_item = sent_object("days_item_data", days_item_data)

            days.append(days_item)

        groups = []
        for groups_item_data in self.groups:
            groups_item = sent_object("groups_item_data", groups_item_data)

            groups.append(groups_item)

        has_groups_left_out = self.has_groups_left_out

        message: dict[str, Any] | None
        if isinstance(self.message, (CostAlertPreviewMessage, Mapping)):
            message = sent_object("message", self.message)

        else:
            message = self.message

        providers_without_cost_basis = []
        for providers_without_cost_basis_item_data in self.providers_without_cost_basis:
            providers_without_cost_basis_item = sent_object(
                "providers_without_cost_basis_item_data",
                providers_without_cost_basis_item_data,
            )

            providers_without_cost_basis.append(providers_without_cost_basis_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "currency": currency,
                "startDate": start_date,
                "endDate": end_date,
                "firedDayCount": fired_day_count,
                "notificationCount": notification_count,
                "days": days,
                "groups": groups,
                "hasGroupsLeftOut": has_groups_left_out,
                "message": message,
                "providersWithoutCostBasis": providers_without_cost_basis,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_alert_preview_day import CostAlertPreviewDay
        from ..models.cost_alert_preview_group import CostAlertPreviewGroup
        from ..models.cost_alert_preview_message import CostAlertPreviewMessage
        from ..models.provider_unstated_cost import ProviderUnstatedCost

        d = dict(src_dict)
        currency = d.pop("currency")

        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        end_date = datetime.date.fromisoformat(d.pop("endDate"))

        fired_day_count = d.pop("firedDayCount")

        notification_count = d.pop("notificationCount")

        days = []
        _days = d.pop("days")
        for days_item_data in _days:
            days_item = CostAlertPreviewDay.from_dict(days_item_data)

            days.append(days_item)

        groups = []
        _groups = d.pop("groups")
        for groups_item_data in _groups:
            groups_item = CostAlertPreviewGroup.from_dict(groups_item_data)

            groups.append(groups_item)

        has_groups_left_out = d.pop("hasGroupsLeftOut")

        def _parse_message(data: object) -> CostAlertPreviewMessage | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                message_type_0 = CostAlertPreviewMessage.from_dict(data)

                return message_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostAlertPreviewMessage | None, data)

        message = _parse_message(d.pop("message"))

        providers_without_cost_basis = []
        _providers_without_cost_basis = d.pop("providersWithoutCostBasis")
        for providers_without_cost_basis_item_data in _providers_without_cost_basis:
            providers_without_cost_basis_item = ProviderUnstatedCost.from_dict(
                providers_without_cost_basis_item_data
            )

            providers_without_cost_basis.append(providers_without_cost_basis_item)

        cost_alert_preview = cls(
            currency=currency,
            start_date=start_date,
            end_date=end_date,
            fired_day_count=fired_day_count,
            notification_count=notification_count,
            days=days,
            groups=groups,
            has_groups_left_out=has_groups_left_out,
            message=message,
            providers_without_cost_basis=providers_without_cost_basis,
        )

        return cost_alert_preview
