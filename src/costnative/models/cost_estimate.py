from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_instant, sent_object
from ..models.amounts_withheld_reason import AmountsWithheldReason
from ..models.cost_estimate_outcome import CostEstimateOutcome
from ..models.cost_estimate_status import CostEstimateStatus

if TYPE_CHECKING:
    from ..models.cost_estimate_actual import CostEstimateActual
    from ..models.cost_estimate_planned import CostEstimatePlanned
    from ..models.cost_estimate_resource import CostEstimateResource
    from ..models.cost_estimate_tag import CostEstimateTag


T = TypeVar("T", bound="CostEstimate")


@_attrs_define
class CostEstimate:
    """
    Attributes:
        id (str): The estimate's ID.
        workspace_id (str): The workspace the estimate is in.
        repository (None | str): The repository of the pull request the estimate is for. Null for a named plan.
        pull_request (int | None): The number of the pull request the estimate is for. Null for a named plan.
        plan (None | str): The name of the planned change the estimate is for. Null for a pull request.
        source (str): The tool that made the estimate, such as `infracost`.
        source_version (None | str): The version of that tool. Null when it was not sent.
        commit (None | str): The commit the estimate was made at. Null when it was not sent.
        url (None | str): Where a person can read the change. Null when it was not sent.
        currency (str): The currency of the amounts, as an ISO 4217 code such as `EUR`.
        tag (CostEstimateTag | None): The tag the change is measured by as a whole. Null when it is measured resource by
            resource, and when the tag's key is restricted and the token may not read it.
        status (CostEstimateStatus | str): How far the change is: `proposed`, `applied`, `reconciled` once its cost was
            measured, `inconclusive` when it could not be, or `expired` when it was neither posted again nor applied for 90
            days. A later post makes an expired one `proposed` again.
        applied_date (datetime.date | None): The day the change was applied, in the workspace's calendar. The cost
            before it and from it on is compared. Null until it is applied.
        outcome (CostEstimateOutcome | str | None): What came of measuring the change: `reconciled`, or why it was
            inconclusive. Null until then, when it expired, and when the token may not read costs (`viewCosts`).
        planned (CostEstimatePlanned): What the change was estimated to cost a month, over the resources that have a
            price.
        actual (CostEstimateActual | None): What the change was measured to cost a month. Null until it is reconciled,
            and when the token may not read costs (`viewCosts`) or the key of its tag.
        amounts_withheld_reason (AmountsWithheldReason | str | None): Why `actual` is left out for this token:
            `missingCapability` when it may not read costs (`viewCosts`), which leaves out `outcome` and `resources` too, or
            `restrictedTagKey` when the change was measured through a tag key the token may not read. Null when nothing is
            left out.
        resource_count (int): How many resources the estimate holds.
        resources (list[CostEstimateResource] | None): The estimate's resources. Null in a list of estimates, and when
            the token may not read costs (`viewCosts`).
        created_at (datetime.datetime): When the estimate was created.
        updated_at (datetime.datetime | None): When the estimate last changed. Null before the first change.
        closed_at (datetime.datetime | None): When the estimate was reconciled, found inconclusive or expired. Null
            while it is open.
    """

    id: str
    workspace_id: str
    repository: None | str
    pull_request: int | None
    plan: None | str
    source: str
    source_version: None | str
    commit: None | str
    url: None | str
    currency: str
    tag: CostEstimateTag | None
    status: CostEstimateStatus | str
    applied_date: datetime.date | None
    outcome: CostEstimateOutcome | str | None
    planned: CostEstimatePlanned
    actual: CostEstimateActual | None
    amounts_withheld_reason: AmountsWithheldReason | str | None
    resource_count: int
    resources: list[CostEstimateResource] | None
    created_at: datetime.datetime
    updated_at: datetime.datetime | None
    closed_at: datetime.datetime | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.cost_estimate_actual import CostEstimateActual
        from ..models.cost_estimate_tag import CostEstimateTag

        id = self.id

        workspace_id = self.workspace_id

        repository: None | str
        repository = self.repository

        pull_request: int | None
        pull_request = self.pull_request

        plan: None | str
        plan = self.plan

        source = self.source

        source_version: None | str
        source_version = self.source_version

        commit: None | str
        commit = self.commit

        url: None | str
        url = self.url

        currency = self.currency

        tag: dict[str, Any] | None
        if isinstance(self.tag, (CostEstimateTag, Mapping)):
            tag = sent_object("tag", self.tag)

        else:
            tag = self.tag

        status = self.status

        applied_date: None | str
        if isinstance(self.applied_date, datetime.date):
            applied_date = sent_day("applied_date", self.applied_date)

        else:
            applied_date = self.applied_date

        outcome: None | str
        outcome = self.outcome

        planned = sent_object("planned", self.planned)

        actual: dict[str, Any] | None
        if isinstance(self.actual, (CostEstimateActual, Mapping)):
            actual = sent_object("actual", self.actual)

        else:
            actual = self.actual

        amounts_withheld_reason: None | str
        amounts_withheld_reason = self.amounts_withheld_reason

        resource_count = self.resource_count

        resources: list[dict[str, Any]] | None
        if isinstance(self.resources, list):
            resources = []
            for resources_type_0_item_data in self.resources:
                resources_type_0_item = sent_object(
                    "resources_type_0_item_data", resources_type_0_item_data
                )

                resources.append(resources_type_0_item)

        else:
            resources = self.resources

        created_at = sent_instant("created_at", self.created_at)

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = sent_instant("updated_at", self.updated_at)

        else:
            updated_at = self.updated_at

        closed_at: None | str
        if isinstance(self.closed_at, datetime.datetime):
            closed_at = sent_instant("closed_at", self.closed_at)

        else:
            closed_at = self.closed_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "workspaceId": workspace_id,
                "repository": repository,
                "pullRequest": pull_request,
                "plan": plan,
                "source": source,
                "sourceVersion": source_version,
                "commit": commit,
                "url": url,
                "currency": currency,
                "tag": tag,
                "status": status,
                "appliedDate": applied_date,
                "outcome": outcome,
                "planned": planned,
                "actual": actual,
                "amountsWithheldReason": amounts_withheld_reason,
                "resourceCount": resource_count,
                "resources": resources,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "closedAt": closed_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_estimate_actual import CostEstimateActual
        from ..models.cost_estimate_planned import CostEstimatePlanned
        from ..models.cost_estimate_resource import CostEstimateResource
        from ..models.cost_estimate_tag import CostEstimateTag

        d = dict(src_dict)
        id = d.pop("id")

        workspace_id = d.pop("workspaceId")

        def _parse_repository(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        repository = _parse_repository(d.pop("repository"))

        def _parse_pull_request(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        pull_request = _parse_pull_request(d.pop("pullRequest"))

        def _parse_plan(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        plan = _parse_plan(d.pop("plan"))

        source = d.pop("source")

        def _parse_source_version(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source_version = _parse_source_version(d.pop("sourceVersion"))

        def _parse_commit(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        commit = _parse_commit(d.pop("commit"))

        def _parse_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        url = _parse_url(d.pop("url"))

        currency = d.pop("currency")

        def _parse_tag(data: object) -> CostEstimateTag | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                tag_type_0 = CostEstimateTag.from_dict(data)

                return tag_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostEstimateTag | None, data)

        tag = _parse_tag(d.pop("tag"))

        status = d.pop("status")

        def _parse_applied_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                applied_date_type_0 = datetime.date.fromisoformat(data)

                return applied_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        applied_date = _parse_applied_date(d.pop("appliedDate"))

        def _parse_outcome(data: object) -> CostEstimateOutcome | str | None:
            if data is None:
                return data
            return cast(CostEstimateOutcome | str | None, data)

        outcome = _parse_outcome(d.pop("outcome"))

        planned = CostEstimatePlanned.from_dict(d.pop("planned"))

        def _parse_actual(data: object) -> CostEstimateActual | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                actual_type_0 = CostEstimateActual.from_dict(data)

                return actual_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostEstimateActual | None, data)

        actual = _parse_actual(d.pop("actual"))

        def _parse_amounts_withheld_reason(
            data: object,
        ) -> AmountsWithheldReason | str | None:
            if data is None:
                return data
            return cast(AmountsWithheldReason | str | None, data)

        amounts_withheld_reason = _parse_amounts_withheld_reason(
            d.pop("amountsWithheldReason")
        )

        resource_count = d.pop("resourceCount")

        def _parse_resources(data: object) -> list[CostEstimateResource] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                resources_type_0 = []
                _resources_type_0 = data
                for resources_type_0_item_data in _resources_type_0:
                    resources_type_0_item = CostEstimateResource.from_dict(
                        resources_type_0_item_data
                    )

                    resources_type_0.append(resources_type_0_item)

                return resources_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CostEstimateResource] | None, data)

        resources = _parse_resources(d.pop("resources"))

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

        def _parse_closed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_at_type_0 = datetime.datetime.fromisoformat(data)

                return closed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        closed_at = _parse_closed_at(d.pop("closedAt"))

        cost_estimate = cls(
            id=id,
            workspace_id=workspace_id,
            repository=repository,
            pull_request=pull_request,
            plan=plan,
            source=source,
            source_version=source_version,
            commit=commit,
            url=url,
            currency=currency,
            tag=tag,
            status=status,
            applied_date=applied_date,
            outcome=outcome,
            planned=planned,
            actual=actual,
            amounts_withheld_reason=amounts_withheld_reason,
            resource_count=resource_count,
            resources=resources,
            created_at=created_at,
            updated_at=updated_at,
            closed_at=closed_at,
        )

        return cost_estimate
