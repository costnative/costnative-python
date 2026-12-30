from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object
from ..models.cost_change_type import CostChangeType

if TYPE_CHECKING:
    from ..models.cost_change_split import CostChangeSplit
    from ..models.cost_run_rate import CostRunRate


T = TypeVar("T", bound="CostChangeComponent")


@_attrs_define
class CostChangeComponent:
    """
    Attributes:
        value (str): The service, resource, account ID or segment, as a cost filter names it. Empty for cost without
            one, such as a charge that names no resource.
        cost (str): The cost over the days compared of the month.
        previous_cost (str): The cost over the period before.
        change (str): The cost less the cost before. Positive is a rise.
        type_ (CostChangeType | str): How the cost moved: `added` when there was none before, `removed` when there is
            none now, `increased`, `decreased` or `unchanged`.
        cost_start_date (datetime.date | None): The day of the month the cost began and then stayed, for two days or
            more. Null when it was there from the first day, stopped again, began on the last day compared, or had come and
            gone earlier in the month and has not since run for 3 days and longer than before.
        run_rate (CostRunRate | None): What the component costs over the whole month at its daily cost since
            `cost_start_date`. Null without a `cost_start_date`, and until it has run for 3 days.
        split (CostChangeSplit | None): Why the cost moved: usage, rate or mix. Null when it could not be read.
    """

    value: str
    cost: str
    previous_cost: str
    change: str
    type_: CostChangeType | str
    cost_start_date: datetime.date | None
    run_rate: CostRunRate | None
    split: CostChangeSplit | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.cost_change_split import CostChangeSplit
        from ..models.cost_run_rate import CostRunRate

        value = self.value

        cost = self.cost

        previous_cost = self.previous_cost

        change = self.change

        type_ = self.type_

        cost_start_date: None | str
        if isinstance(self.cost_start_date, datetime.date):
            cost_start_date = sent_day("cost_start_date", self.cost_start_date)

        else:
            cost_start_date = self.cost_start_date

        run_rate: dict[str, Any] | None
        if isinstance(self.run_rate, (CostRunRate, Mapping)):
            run_rate = sent_object("run_rate", self.run_rate)

        else:
            run_rate = self.run_rate

        split: dict[str, Any] | None
        if isinstance(self.split, (CostChangeSplit, Mapping)):
            split = sent_object("split", self.split)

        else:
            split = self.split

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "value": value,
                "cost": cost,
                "previousCost": previous_cost,
                "change": change,
                "type": type_,
                "costStartDate": cost_start_date,
                "runRate": run_rate,
                "split": split,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_change_split import CostChangeSplit
        from ..models.cost_run_rate import CostRunRate

        d = dict(src_dict)
        value = d.pop("value")

        cost = d.pop("cost")

        previous_cost = d.pop("previousCost")

        change = d.pop("change")

        type_ = d.pop("type")

        def _parse_cost_start_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cost_start_date_type_0 = datetime.date.fromisoformat(data)

                return cost_start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        cost_start_date = _parse_cost_start_date(d.pop("costStartDate"))

        def _parse_run_rate(data: object) -> CostRunRate | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                run_rate_type_0 = CostRunRate.from_dict(data)

                return run_rate_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostRunRate | None, data)

        run_rate = _parse_run_rate(d.pop("runRate"))

        def _parse_split(data: object) -> CostChangeSplit | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                split_type_0 = CostChangeSplit.from_dict(data)

                return split_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostChangeSplit | None, data)

        split = _parse_split(d.pop("split"))

        cost_change_component = cls(
            value=value,
            cost=cost,
            previous_cost=previous_cost,
            change=change,
            type_=type_,
            cost_start_date=cost_start_date,
            run_rate=run_rate,
            split=split,
        )

        return cost_change_component
