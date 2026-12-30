from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_instant, sent_object
from ..models.savings_finding_rating import SavingsFindingRating
from ..models.savings_finding_source import SavingsFindingSource
from ..models.savings_finding_status import SavingsFindingStatus
from ..models.savings_finding_type import SavingsFindingType

if TYPE_CHECKING:
    from ..models.savings_measurement import SavingsMeasurement


T = TypeVar("T", bound="SavingsFinding")


@_attrs_define
class SavingsFinding:
    """
    Attributes:
        id (str): The savings finding's ID.
        workspace_id (str): The workspace the savings finding is in.
        title (str): The savings finding's title.
        evidence (str): Why the savings finding saves money, such as the usage it was read from.
        estimated_monthly_saving (str): What the change is estimated to save a month, in `currency`.
        currency (str): The currency of the amounts, as an ISO 4217 code such as `EUR`.
        estimate_basis (str): What the estimate was worked out from, in words, such as `Provider estimate`, `Billed
            cost` or `Costnative estimate`. When `source` is `manual` or `curated`, its author's own words.
        owner_name (None | str): The owner a member assigned, or the one its author named when `source` is `manual` or
            `curated`. Null when nobody is assigned, and `owner_segment_name` can still say whose cost it is.
        owner_segment_id (None | str): The segment that more than half of the savings finding's cost belongs to, worked
            out once a day. Null when no segment holds that much, and when `source` is `manual` or `curated`.
        owner_segment_name (None | str): The name of that segment. Null when there is none.
        confidence (SavingsFindingRating | str): How sure the saving is: `low`, `medium` or `high`.
        risk (SavingsFindingRating | str): How risky the change is: `low`, `medium` or `high`.
        effort (SavingsFindingRating | str): How much work the change is: `low`, `medium` or `high`.
        status (SavingsFindingStatus | str): Where the savings finding stands: `open`, `accepted`, `implemented`,
            `verified` once a measurement confirmed the saving, `declined`, or `withdrawn` when it is no longer recommended.
        decline_reason (None | str): Why the savings finding was declined. Null when it was not.
        savings_decline_rule_id (None | str): The decline rule that declined the savings finding. Null when a person
            did, or nobody.
        verified_monthly_saving (None | str): What a measurement confirmed the change to save a month, in `currency`.
            Null until one did.
        source (SavingsFindingSource | str): Where the savings finding comes from: `manual` for the workspace's own,
            `curated` for one Costnative wrote, or the recommendations or analysis that found it, such as
            `awsCostOptimizationHub` or `billingAnalysis`.
        type_ (None | SavingsFindingType | str): What the savings finding asks for, such as `rightsizing`, `idle` or
            `commitmentPurchase`. Null when `source` is `manual` or `curated`.
        recommendation_type (None | str): What `source` calls the recommendation, such as `Rightsize/Ec2Instance`, which
            a decline rule names. Null when `source` is `manual` or `curated`.
        resource_id (None | str): The provider's ID of the resource the savings finding is about. Null when `source` is
            `manual` or `curated`.
        account_id (None | str): The account, subscription, project or cluster the savings finding is in. Null when it
            names none.
        region (None | str): The provider's region. Null when the savings finding names none.
        filter_query (None | str): The cost a measurement of the savings finding reads, as CQL. Null when `source` is
            `manual` or `curated`.
        last_seen_at (datetime.datetime | None): When the savings finding was last recommended. Null when `source` is
            `manual` or `curated`.
        last_measurement (None | SavingsMeasurement): The latest measurement of the savings finding. Null when it was
            never measured.
        accepted_at (datetime.datetime | None): When the savings finding was accepted. Null when it was not.
        implemented_at (datetime.datetime | None): When the savings finding was marked implemented. Null when it was
            not.
        implemented_date (datetime.date | None): The day the change was made, in the workspace's time zone, which later
            measurements start from. Null until the savings finding is implemented, and for one marked implemented before
            this day was recorded.
        verified_at (datetime.datetime | None): When a measurement last confirmed the saving. A later one can have found
            it gone, so read `status` too. Null when none has.
        declined_at (datetime.datetime | None): When the savings finding was declined. Null when it was not.
        created_at (datetime.datetime): When the savings finding was created.
        updated_at (datetime.datetime | None): When the savings finding last changed. Null before the first change.
    """

    id: str
    workspace_id: str
    title: str
    evidence: str
    estimated_monthly_saving: str
    currency: str
    estimate_basis: str
    owner_name: None | str
    owner_segment_id: None | str
    owner_segment_name: None | str
    confidence: SavingsFindingRating | str
    risk: SavingsFindingRating | str
    effort: SavingsFindingRating | str
    status: SavingsFindingStatus | str
    decline_reason: None | str
    savings_decline_rule_id: None | str
    verified_monthly_saving: None | str
    source: SavingsFindingSource | str
    type_: None | SavingsFindingType | str
    recommendation_type: None | str
    resource_id: None | str
    account_id: None | str
    region: None | str
    filter_query: None | str
    last_seen_at: datetime.datetime | None
    last_measurement: None | SavingsMeasurement
    accepted_at: datetime.datetime | None
    implemented_at: datetime.datetime | None
    implemented_date: datetime.date | None
    verified_at: datetime.datetime | None
    declined_at: datetime.datetime | None
    created_at: datetime.datetime
    updated_at: datetime.datetime | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.savings_measurement import SavingsMeasurement

        id = self.id

        workspace_id = self.workspace_id

        title = self.title

        evidence = self.evidence

        estimated_monthly_saving = self.estimated_monthly_saving

        currency = self.currency

        estimate_basis = self.estimate_basis

        owner_name: None | str
        owner_name = self.owner_name

        owner_segment_id: None | str
        owner_segment_id = self.owner_segment_id

        owner_segment_name: None | str
        owner_segment_name = self.owner_segment_name

        confidence = self.confidence

        risk = self.risk

        effort = self.effort

        status = self.status

        decline_reason: None | str
        decline_reason = self.decline_reason

        savings_decline_rule_id: None | str
        savings_decline_rule_id = self.savings_decline_rule_id

        verified_monthly_saving: None | str
        verified_monthly_saving = self.verified_monthly_saving

        source = self.source

        type_: None | str
        type_ = self.type_

        recommendation_type: None | str
        recommendation_type = self.recommendation_type

        resource_id: None | str
        resource_id = self.resource_id

        account_id: None | str
        account_id = self.account_id

        region: None | str
        region = self.region

        filter_query: None | str
        filter_query = self.filter_query

        last_seen_at: None | str
        if isinstance(self.last_seen_at, datetime.datetime):
            last_seen_at = sent_instant("last_seen_at", self.last_seen_at)

        else:
            last_seen_at = self.last_seen_at

        last_measurement: dict[str, Any] | None
        if isinstance(self.last_measurement, (SavingsMeasurement, Mapping)):
            last_measurement = sent_object("last_measurement", self.last_measurement)

        else:
            last_measurement = self.last_measurement

        accepted_at: None | str
        if isinstance(self.accepted_at, datetime.datetime):
            accepted_at = sent_instant("accepted_at", self.accepted_at)

        else:
            accepted_at = self.accepted_at

        implemented_at: None | str
        if isinstance(self.implemented_at, datetime.datetime):
            implemented_at = sent_instant("implemented_at", self.implemented_at)

        else:
            implemented_at = self.implemented_at

        implemented_date: None | str
        if isinstance(self.implemented_date, datetime.date):
            implemented_date = sent_day("implemented_date", self.implemented_date)

        else:
            implemented_date = self.implemented_date

        verified_at: None | str
        if isinstance(self.verified_at, datetime.datetime):
            verified_at = sent_instant("verified_at", self.verified_at)

        else:
            verified_at = self.verified_at

        declined_at: None | str
        if isinstance(self.declined_at, datetime.datetime):
            declined_at = sent_instant("declined_at", self.declined_at)

        else:
            declined_at = self.declined_at

        created_at = sent_instant("created_at", self.created_at)

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = sent_instant("updated_at", self.updated_at)

        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "workspaceId": workspace_id,
                "title": title,
                "evidence": evidence,
                "estimatedMonthlySaving": estimated_monthly_saving,
                "currency": currency,
                "estimateBasis": estimate_basis,
                "ownerName": owner_name,
                "ownerSegmentId": owner_segment_id,
                "ownerSegmentName": owner_segment_name,
                "confidence": confidence,
                "risk": risk,
                "effort": effort,
                "status": status,
                "declineReason": decline_reason,
                "savingsDeclineRuleId": savings_decline_rule_id,
                "verifiedMonthlySaving": verified_monthly_saving,
                "source": source,
                "type": type_,
                "recommendationType": recommendation_type,
                "resourceId": resource_id,
                "accountId": account_id,
                "region": region,
                "filterQuery": filter_query,
                "lastSeenAt": last_seen_at,
                "lastMeasurement": last_measurement,
                "acceptedAt": accepted_at,
                "implementedAt": implemented_at,
                "implementedDate": implemented_date,
                "verifiedAt": verified_at,
                "declinedAt": declined_at,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.savings_measurement import SavingsMeasurement

        d = dict(src_dict)
        id = d.pop("id")

        workspace_id = d.pop("workspaceId")

        title = d.pop("title")

        evidence = d.pop("evidence")

        estimated_monthly_saving = d.pop("estimatedMonthlySaving")

        currency = d.pop("currency")

        estimate_basis = d.pop("estimateBasis")

        def _parse_owner_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        owner_name = _parse_owner_name(d.pop("ownerName"))

        def _parse_owner_segment_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        owner_segment_id = _parse_owner_segment_id(d.pop("ownerSegmentId"))

        def _parse_owner_segment_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        owner_segment_name = _parse_owner_segment_name(d.pop("ownerSegmentName"))

        confidence = d.pop("confidence")

        risk = d.pop("risk")

        effort = d.pop("effort")

        status = d.pop("status")

        def _parse_decline_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        decline_reason = _parse_decline_reason(d.pop("declineReason"))

        def _parse_savings_decline_rule_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        savings_decline_rule_id = _parse_savings_decline_rule_id(
            d.pop("savingsDeclineRuleId")
        )

        def _parse_verified_monthly_saving(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        verified_monthly_saving = _parse_verified_monthly_saving(
            d.pop("verifiedMonthlySaving")
        )

        source = d.pop("source")

        def _parse_type_(data: object) -> None | SavingsFindingType | str:
            if data is None:
                return data
            return cast(None | SavingsFindingType | str, data)

        type_ = _parse_type_(d.pop("type"))

        def _parse_recommendation_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        recommendation_type = _parse_recommendation_type(d.pop("recommendationType"))

        def _parse_resource_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        resource_id = _parse_resource_id(d.pop("resourceId"))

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

        def _parse_filter_query(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        filter_query = _parse_filter_query(d.pop("filterQuery"))

        def _parse_last_seen_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_seen_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_seen_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_seen_at = _parse_last_seen_at(d.pop("lastSeenAt"))

        def _parse_last_measurement(data: object) -> None | SavingsMeasurement:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_measurement_type_0 = SavingsMeasurement.from_dict(data)

                return last_measurement_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SavingsMeasurement, data)

        last_measurement = _parse_last_measurement(d.pop("lastMeasurement"))

        def _parse_accepted_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                accepted_at_type_0 = datetime.datetime.fromisoformat(data)

                return accepted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        accepted_at = _parse_accepted_at(d.pop("acceptedAt"))

        def _parse_implemented_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                implemented_at_type_0 = datetime.datetime.fromisoformat(data)

                return implemented_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        implemented_at = _parse_implemented_at(d.pop("implementedAt"))

        def _parse_implemented_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                implemented_date_type_0 = datetime.date.fromisoformat(data)

                return implemented_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        implemented_date = _parse_implemented_date(d.pop("implementedDate"))

        def _parse_verified_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verified_at_type_0 = datetime.datetime.fromisoformat(data)

                return verified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        verified_at = _parse_verified_at(d.pop("verifiedAt"))

        def _parse_declined_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                declined_at_type_0 = datetime.datetime.fromisoformat(data)

                return declined_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        declined_at = _parse_declined_at(d.pop("declinedAt"))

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

        savings_finding = cls(
            id=id,
            workspace_id=workspace_id,
            title=title,
            evidence=evidence,
            estimated_monthly_saving=estimated_monthly_saving,
            currency=currency,
            estimate_basis=estimate_basis,
            owner_name=owner_name,
            owner_segment_id=owner_segment_id,
            owner_segment_name=owner_segment_name,
            confidence=confidence,
            risk=risk,
            effort=effort,
            status=status,
            decline_reason=decline_reason,
            savings_decline_rule_id=savings_decline_rule_id,
            verified_monthly_saving=verified_monthly_saving,
            source=source,
            type_=type_,
            recommendation_type=recommendation_type,
            resource_id=resource_id,
            account_id=account_id,
            region=region,
            filter_query=filter_query,
            last_seen_at=last_seen_at,
            last_measurement=last_measurement,
            accepted_at=accepted_at,
            implemented_at=implemented_at,
            implemented_date=implemented_date,
            verified_at=verified_at,
            declined_at=declined_at,
            created_at=created_at,
            updated_at=updated_at,
        )

        return savings_finding
