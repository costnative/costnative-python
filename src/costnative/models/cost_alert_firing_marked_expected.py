from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.cost_alert_firing import CostAlertFiring
    from ..models.note_cost_report import NoteCostReport


T = TypeVar("T", bound="CostAlertFiringMarkedExpected")


@_attrs_define
class CostAlertFiringMarkedExpected:
    """
    Attributes:
        firing (CostAlertFiring): The firing, with who acknowledged it. One that was over stays `resolved`.
        note_id (None | str): The note that was left. Deleting it takes the note back, and with an `expectedUntilDate`
            ends the quiet. Null when no cost report shows the alert's cost, so none was left, and when none that does is
            shared with you.
        cost_reports (list[NoteCostReport]): The cost reports that show the alert's cost, now carry the note and are
            shared with you. One not shared with you carries it too but is not listed. At most 10.
    """

    firing: CostAlertFiring
    note_id: None | str
    cost_reports: list[NoteCostReport]

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        firing = sent_object("firing", self.firing)

        note_id: None | str
        note_id = self.note_id

        cost_reports = []
        for cost_reports_item_data in self.cost_reports:
            cost_reports_item = sent_object(
                "cost_reports_item_data", cost_reports_item_data
            )

            cost_reports.append(cost_reports_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "firing": firing,
                "noteId": note_id,
                "costReports": cost_reports,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_alert_firing import CostAlertFiring
        from ..models.note_cost_report import NoteCostReport

        d = dict(src_dict)
        firing = CostAlertFiring.from_dict(d.pop("firing"))

        def _parse_note_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        note_id = _parse_note_id(d.pop("noteId"))

        cost_reports = []
        _cost_reports = d.pop("costReports")
        for cost_reports_item_data in _cost_reports:
            cost_reports_item = NoteCostReport.from_dict(cost_reports_item_data)

            cost_reports.append(cost_reports_item)

        cost_alert_firing_marked_expected = cls(
            firing=firing,
            note_id=note_id,
            cost_reports=cost_reports,
        )

        return cost_alert_firing_marked_expected
