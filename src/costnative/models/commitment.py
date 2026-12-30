from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_instant
from ..models.commitment_expiry_status import CommitmentExpiryStatus
from ..models.commitment_payment_option import CommitmentPaymentOption
from ..models.commitment_type import CommitmentType
from ..models.provider_key import ProviderKey

T = TypeVar("T", bound="Commitment")


@_attrs_define
class Commitment:
    """
    Attributes:
        id (str): The provider's own ID of the commitment, such as a Savings Plan's ARN or an Azure reservation's
            resource ID.
        connection_id (str): The connection the commitment comes from.
        connection_name (str): The connection's name.
        provider (ProviderKey | str): The provider's key, such as `aws`.
        type_ (CommitmentType | str): What the commitment is: `reservation`, `savingsPlan`, `committedUseDiscount`, or
            `consumptionCommitment` for an amount to spend with Azure.
        description (None | str): What the commitment is for, as the provider names it. Null when it names nothing.
        account_id (None | str): The provider's own ID of the account that holds the commitment. Null when the provider
            names none.
        region (None | str): The provider's region. Null when the provider names none.
        service_name (None | str): The provider's name for the service. Null when the provider names none.
        status (CommitmentExpiryStatus | str): How close the commitment is to its end: `active`, `expiring` within the
            workspace's notice period, `expired`, or `unknown` when the provider states no end.
        provider_status (None | str): The provider's own word for its state, such as `Active` or `Retired`. Null when it
            states none.
        starts_at (datetime.datetime | None): When the commitment starts. Null when the provider does not say.
        ends_at (datetime.datetime | None): When the commitment ends. Null when the provider does not say.
        days_until_expiry (int | None): How many whole days are left until it ends. Negative once it has ended. Null
            when it has no end.
        term_years (int | None): How many years it runs: `1`, `3` or `5`. Null for any other length, and when its start
            or end is not known.
        payment_option (CommitmentPaymentOption | str | None): How it is paid: `allUpfront`, `partialUpfront` or
            `noUpfront`. Null when the provider does not say.
        hourly_commitment (None | str): What the commitment costs an hour, in `currency`. Null when it is not known, and
            for a `consumptionCommitment`.
        full_term_cost (None | str): What the commitment costs from start to end, in `currency`. For a
            `consumptionCommitment`, the amount to spend. Null when it is not known.
        utilization_percent (float | None): How much of the commitment was used from `utilization_start_date` to
            `utilization_end_date`, in percent. For a `consumptionCommitment`, how much of the amount is spent. Null when
            the provider does not say.
        unused_cost (None | str): What the unused part cost from `utilization_start_date` to `utilization_end_date`, in
            `currency`. Null when it is not known.
        remaining_amount (None | str): What is left to spend of a `consumptionCommitment`, in `currency`. Null for every
            other type, and when the provider does not say.
        currency (None | str): The currency of the amounts, as an ISO 4217 code. Null when neither the provider nor the
            bill states one.
        utilization_start_date (datetime.date): The first day of the 30-day window the use was measured over.
        utilization_end_date (datetime.date): The last day of the window the use was measured over, itself included.
        last_read_at (datetime.datetime): When the commitment was last read from the provider.
    """

    id: str
    connection_id: str
    connection_name: str
    provider: ProviderKey | str
    type_: CommitmentType | str
    description: None | str
    account_id: None | str
    region: None | str
    service_name: None | str
    status: CommitmentExpiryStatus | str
    provider_status: None | str
    starts_at: datetime.datetime | None
    ends_at: datetime.datetime | None
    days_until_expiry: int | None
    term_years: int | None
    payment_option: CommitmentPaymentOption | str | None
    hourly_commitment: None | str
    full_term_cost: None | str
    utilization_percent: float | None
    unused_cost: None | str
    remaining_amount: None | str
    currency: None | str
    utilization_start_date: datetime.date
    utilization_end_date: datetime.date
    last_read_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        connection_id = self.connection_id

        connection_name = self.connection_name

        provider = self.provider

        type_ = self.type_

        description: None | str
        description = self.description

        account_id: None | str
        account_id = self.account_id

        region: None | str
        region = self.region

        service_name: None | str
        service_name = self.service_name

        status = self.status

        provider_status: None | str
        provider_status = self.provider_status

        starts_at: None | str
        if isinstance(self.starts_at, datetime.datetime):
            starts_at = sent_instant("starts_at", self.starts_at)

        else:
            starts_at = self.starts_at

        ends_at: None | str
        if isinstance(self.ends_at, datetime.datetime):
            ends_at = sent_instant("ends_at", self.ends_at)

        else:
            ends_at = self.ends_at

        days_until_expiry: int | None
        days_until_expiry = self.days_until_expiry

        term_years: int | None
        term_years = self.term_years

        payment_option: None | str
        payment_option = self.payment_option

        hourly_commitment: None | str
        hourly_commitment = self.hourly_commitment

        full_term_cost: None | str
        full_term_cost = self.full_term_cost

        utilization_percent: float | None
        utilization_percent = self.utilization_percent

        unused_cost: None | str
        unused_cost = self.unused_cost

        remaining_amount: None | str
        remaining_amount = self.remaining_amount

        currency: None | str
        currency = self.currency

        utilization_start_date = sent_day(
            "utilization_start_date", self.utilization_start_date
        )

        utilization_end_date = sent_day(
            "utilization_end_date", self.utilization_end_date
        )

        last_read_at = sent_instant("last_read_at", self.last_read_at)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "connectionId": connection_id,
                "connectionName": connection_name,
                "provider": provider,
                "type": type_,
                "description": description,
                "accountId": account_id,
                "region": region,
                "serviceName": service_name,
                "status": status,
                "providerStatus": provider_status,
                "startsAt": starts_at,
                "endsAt": ends_at,
                "daysUntilExpiry": days_until_expiry,
                "termYears": term_years,
                "paymentOption": payment_option,
                "hourlyCommitment": hourly_commitment,
                "fullTermCost": full_term_cost,
                "utilizationPercent": utilization_percent,
                "unusedCost": unused_cost,
                "remainingAmount": remaining_amount,
                "currency": currency,
                "utilizationStartDate": utilization_start_date,
                "utilizationEndDate": utilization_end_date,
                "lastReadAt": last_read_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        connection_id = d.pop("connectionId")

        connection_name = d.pop("connectionName")

        provider = d.pop("provider")

        type_ = d.pop("type")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        def _parse_account_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        account_id = _parse_account_id(d.pop("accountId"))

        def _parse_region(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        region = _parse_region(d.pop("region"))

        def _parse_service_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_name = _parse_service_name(d.pop("serviceName"))

        status = d.pop("status")

        def _parse_provider_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        provider_status = _parse_provider_status(d.pop("providerStatus"))

        def _parse_starts_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                starts_at_type_0 = datetime.datetime.fromisoformat(data)

                return starts_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        starts_at = _parse_starts_at(d.pop("startsAt"))

        def _parse_ends_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ends_at_type_0 = datetime.datetime.fromisoformat(data)

                return ends_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        ends_at = _parse_ends_at(d.pop("endsAt"))

        def _parse_days_until_expiry(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        days_until_expiry = _parse_days_until_expiry(d.pop("daysUntilExpiry"))

        def _parse_term_years(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        term_years = _parse_term_years(d.pop("termYears"))

        def _parse_payment_option(data: object) -> CommitmentPaymentOption | str | None:
            if data is None:
                return data
            return cast(CommitmentPaymentOption | str | None, data)

        payment_option = _parse_payment_option(d.pop("paymentOption"))

        def _parse_hourly_commitment(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        hourly_commitment = _parse_hourly_commitment(d.pop("hourlyCommitment"))

        def _parse_full_term_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        full_term_cost = _parse_full_term_cost(d.pop("fullTermCost"))

        def _parse_utilization_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        utilization_percent = _parse_utilization_percent(d.pop("utilizationPercent"))

        def _parse_unused_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        unused_cost = _parse_unused_cost(d.pop("unusedCost"))

        def _parse_remaining_amount(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        remaining_amount = _parse_remaining_amount(d.pop("remainingAmount"))

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        utilization_start_date = datetime.date.fromisoformat(
            d.pop("utilizationStartDate")
        )

        utilization_end_date = datetime.date.fromisoformat(d.pop("utilizationEndDate"))

        last_read_at = datetime.datetime.fromisoformat(d.pop("lastReadAt"))

        commitment = cls(
            id=id,
            connection_id=connection_id,
            connection_name=connection_name,
            provider=provider,
            type_=type_,
            description=description,
            account_id=account_id,
            region=region,
            service_name=service_name,
            status=status,
            provider_status=provider_status,
            starts_at=starts_at,
            ends_at=ends_at,
            days_until_expiry=days_until_expiry,
            term_years=term_years,
            payment_option=payment_option,
            hourly_commitment=hourly_commitment,
            full_term_cost=full_term_cost,
            utilization_percent=utilization_percent,
            unused_cost=unused_cost,
            remaining_amount=remaining_amount,
            currency=currency,
            utilization_start_date=utilization_start_date,
            utilization_end_date=utilization_end_date,
            last_read_at=last_read_at,
        )

        return commitment
