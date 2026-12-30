from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.chart_palette import ChartPalette

if TYPE_CHECKING:
    from ..models.widget_changes_options import WidgetChangesOptions
    from ..models.widget_chart_options import WidgetChartOptions
    from ..models.widget_kpi_options import WidgetKpiOptions
    from ..models.widget_range import WidgetRange
    from ..models.widget_table_options import WidgetTableOptions


T = TypeVar("T", bound="WidgetOptions")


@_attrs_define
class WidgetOptions:
    """
    Attributes:
        palette (ChartPalette | str | None): The colors the chart draws in: `default`, `muted`, `vivid` or `monochrome`.
            Null reads as `default`.
        table (None | WidgetTableOptions): How the table is laid out. Null when nothing of it was chosen.
        range_ (None | WidgetRange): The window, bin and comparison the widget reads in place of the dashboard's. Null
            when it follows the dashboard.
        use_dashboard_grouping (bool | None): Whether the widget is split by the dashboard's `groupBy` in place of its
            report's, where the dashboard has one. Null reads as `false`.
        chart (None | WidgetChartOptions): How the chart is drawn. Null when nothing of it was chosen.
        kpi (None | WidgetKpiOptions): What the widget shows when drawn as `kpi`. Null when nothing of it was chosen.
        changes (None | WidgetChangesOptions): What the widget shows when drawn as `changes`. Null when nothing of it
            was chosen.
    """

    palette: ChartPalette | str | None
    table: None | WidgetTableOptions
    range_: None | WidgetRange
    use_dashboard_grouping: bool | None
    chart: None | WidgetChartOptions
    kpi: None | WidgetKpiOptions
    changes: None | WidgetChangesOptions

    def to_dict(self) -> dict[str, Any]:
        from ..models.widget_changes_options import WidgetChangesOptions
        from ..models.widget_chart_options import WidgetChartOptions
        from ..models.widget_kpi_options import WidgetKpiOptions
        from ..models.widget_range import WidgetRange
        from ..models.widget_table_options import WidgetTableOptions

        palette: None | str
        palette = self.palette

        table: dict[str, Any] | None
        if isinstance(self.table, (WidgetTableOptions, Mapping)):
            table = sent_object("table", self.table)

        else:
            table = self.table

        range_: dict[str, Any] | None
        if isinstance(self.range_, (WidgetRange, Mapping)):
            range_ = sent_object("range_", self.range_)

        else:
            range_ = self.range_

        use_dashboard_grouping: bool | None
        use_dashboard_grouping = self.use_dashboard_grouping

        chart: dict[str, Any] | None
        if isinstance(self.chart, (WidgetChartOptions, Mapping)):
            chart = sent_object("chart", self.chart)

        else:
            chart = self.chart

        kpi: dict[str, Any] | None
        if isinstance(self.kpi, (WidgetKpiOptions, Mapping)):
            kpi = sent_object("kpi", self.kpi)

        else:
            kpi = self.kpi

        changes: dict[str, Any] | None
        if isinstance(self.changes, (WidgetChangesOptions, Mapping)):
            changes = sent_object("changes", self.changes)

        else:
            changes = self.changes

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "palette": palette,
                "table": table,
                "range": range_,
                "useDashboardGrouping": use_dashboard_grouping,
                "chart": chart,
                "kpi": kpi,
                "changes": changes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.widget_changes_options import WidgetChangesOptions
        from ..models.widget_chart_options import WidgetChartOptions
        from ..models.widget_kpi_options import WidgetKpiOptions
        from ..models.widget_range import WidgetRange
        from ..models.widget_table_options import WidgetTableOptions

        d = dict(src_dict)

        def _parse_palette(data: object) -> ChartPalette | str | None:
            if data is None:
                return data
            return cast(ChartPalette | str | None, data)

        palette = _parse_palette(d.pop("palette"))

        def _parse_table(data: object) -> None | WidgetTableOptions:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                table_type_0 = WidgetTableOptions.from_dict(data)

                return table_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | WidgetTableOptions, data)

        table = _parse_table(d.pop("table"))

        def _parse_range_(data: object) -> None | WidgetRange:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                range_type_0 = WidgetRange.from_dict(data)

                return range_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | WidgetRange, data)

        range_ = _parse_range_(d.pop("range"))

        def _parse_use_dashboard_grouping(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        use_dashboard_grouping = _parse_use_dashboard_grouping(
            d.pop("useDashboardGrouping")
        )

        def _parse_chart(data: object) -> None | WidgetChartOptions:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                chart_type_0 = WidgetChartOptions.from_dict(data)

                return chart_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | WidgetChartOptions, data)

        chart = _parse_chart(d.pop("chart"))

        def _parse_kpi(data: object) -> None | WidgetKpiOptions:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                kpi_type_0 = WidgetKpiOptions.from_dict(data)

                return kpi_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | WidgetKpiOptions, data)

        kpi = _parse_kpi(d.pop("kpi"))

        def _parse_changes(data: object) -> None | WidgetChangesOptions:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                changes_type_0 = WidgetChangesOptions.from_dict(data)

                return changes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | WidgetChangesOptions, data)

        changes = _parse_changes(d.pop("changes"))

        widget_options = cls(
            palette=palette,
            table=table,
            range_=range_,
            use_dashboard_grouping=use_dashboard_grouping,
            chart=chart,
            kpi=kpi,
            changes=changes,
        )

        return widget_options
