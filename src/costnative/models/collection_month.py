from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant, sent_object

if TYPE_CHECKING:
    from ..models.currency_amount import CurrencyAmount
    from ..models.month_settlement import MonthSettlement
    from ..models.provider_total import ProviderTotal
    from ..models.restatement import Restatement


T = TypeVar("T", bound="CollectionMonth")


@_attrs_define
class CollectionMonth:
    """
    Attributes:
        month (str): The month, as `YYYY-MM`.
        is_imported (bool): Whether any cost was collected for the month.
        is_importing (bool): Whether some of the month's days are being collected now. Its records and amounts are what
            has arrived so far.
        record_count (int): How many cost records the month has now. It does not prove the month is complete.
        last_imported_at (datetime.datetime | None): When cost of the month was last imported. Null when none was.
        is_on_request (bool): Whether the month is older than the first collection reached, so that only a sync with
            `isFullSync` collects it.
        restatement (None | Restatement): The latest time the month was collected again after it closed. Null when it
            was not.
        amounts (list[CurrencyAmount] | None): The month's billed cost, one amount per billing currency. Empty when the
            month has no records, null when amounts are withheld.
        provider_total (ProviderTotal): How the month compares with the provider's own total.
        settlements (list[MonthSettlement] | None): For cost billed by the month, what the month's days were estimated
            at before the bill came, against what was billed, one entry per billing currency. Empty when nothing was
            estimated, null when amounts are withheld.
    """

    month: str
    is_imported: bool
    is_importing: bool
    record_count: int
    last_imported_at: datetime.datetime | None
    is_on_request: bool
    restatement: None | Restatement
    amounts: list[CurrencyAmount] | None
    provider_total: ProviderTotal
    settlements: list[MonthSettlement] | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.restatement import Restatement

        month = self.month

        is_imported = self.is_imported

        is_importing = self.is_importing

        record_count = self.record_count

        last_imported_at: None | str
        if isinstance(self.last_imported_at, datetime.datetime):
            last_imported_at = sent_instant("last_imported_at", self.last_imported_at)

        else:
            last_imported_at = self.last_imported_at

        is_on_request = self.is_on_request

        restatement: dict[str, Any] | None
        if isinstance(self.restatement, (Restatement, Mapping)):
            restatement = sent_object("restatement", self.restatement)

        else:
            restatement = self.restatement

        amounts: list[dict[str, Any]] | None
        if isinstance(self.amounts, list):
            amounts = []
            for amounts_type_0_item_data in self.amounts:
                amounts_type_0_item = sent_object(
                    "amounts_type_0_item_data", amounts_type_0_item_data
                )

                amounts.append(amounts_type_0_item)

        else:
            amounts = self.amounts

        provider_total = sent_object("provider_total", self.provider_total)

        settlements: list[dict[str, Any]] | None
        if isinstance(self.settlements, list):
            settlements = []
            for settlements_type_0_item_data in self.settlements:
                settlements_type_0_item = sent_object(
                    "settlements_type_0_item_data", settlements_type_0_item_data
                )

                settlements.append(settlements_type_0_item)

        else:
            settlements = self.settlements

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "month": month,
                "isImported": is_imported,
                "isImporting": is_importing,
                "recordCount": record_count,
                "lastImportedAt": last_imported_at,
                "isOnRequest": is_on_request,
                "restatement": restatement,
                "amounts": amounts,
                "providerTotal": provider_total,
                "settlements": settlements,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.currency_amount import CurrencyAmount
        from ..models.month_settlement import MonthSettlement
        from ..models.provider_total import ProviderTotal
        from ..models.restatement import Restatement

        d = dict(src_dict)
        month = d.pop("month")

        is_imported = d.pop("isImported")

        is_importing = d.pop("isImporting")

        record_count = d.pop("recordCount")

        def _parse_last_imported_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_imported_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_imported_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_imported_at = _parse_last_imported_at(d.pop("lastImportedAt"))

        is_on_request = d.pop("isOnRequest")

        def _parse_restatement(data: object) -> None | Restatement:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                restatement_type_0 = Restatement.from_dict(data)

                return restatement_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Restatement, data)

        restatement = _parse_restatement(d.pop("restatement"))

        def _parse_amounts(data: object) -> list[CurrencyAmount] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                amounts_type_0 = []
                _amounts_type_0 = data
                for amounts_type_0_item_data in _amounts_type_0:
                    amounts_type_0_item = CurrencyAmount.from_dict(
                        amounts_type_0_item_data
                    )

                    amounts_type_0.append(amounts_type_0_item)

                return amounts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CurrencyAmount] | None, data)

        amounts = _parse_amounts(d.pop("amounts"))

        provider_total = ProviderTotal.from_dict(d.pop("providerTotal"))

        def _parse_settlements(data: object) -> list[MonthSettlement] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                settlements_type_0 = []
                _settlements_type_0 = data
                for settlements_type_0_item_data in _settlements_type_0:
                    settlements_type_0_item = MonthSettlement.from_dict(
                        settlements_type_0_item_data
                    )

                    settlements_type_0.append(settlements_type_0_item)

                return settlements_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MonthSettlement] | None, data)

        settlements = _parse_settlements(d.pop("settlements"))

        collection_month = cls(
            month=month,
            is_imported=is_imported,
            is_importing=is_importing,
            record_count=record_count,
            last_imported_at=last_imported_at,
            is_on_request=is_on_request,
            restatement=restatement,
            amounts=amounts,
            provider_total=provider_total,
            settlements=settlements,
        )

        return collection_month
