from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_usage_metric_query_request import AiUsageMetricQueryRequest
    from ..models.amplitude_metric_query_request import AmplitudeMetricQueryRequest
    from ..models.aws_metric_query_request import AwsMetricQueryRequest
    from ..models.big_query_table_metric_query_request import (
        BigQueryTableMetricQueryRequest,
    )
    from ..models.click_house_cloud_metric_query_request import (
        ClickHouseCloudMetricQueryRequest,
    )
    from ..models.cursor_metric_query_request import CursorMetricQueryRequest
    from ..models.datadog_metric_query_request import DatadogMetricQueryRequest
    from ..models.gcp_metric_query_request import GcpMetricQueryRequest
    from ..models.git_hub_metric_query_request import GitHubMetricQueryRequest
    from ..models.google_sheets_metric_query_request import (
        GoogleSheetsMetricQueryRequest,
    )
    from ..models.langfuse_metric_query_request import LangfuseMetricQueryRequest
    from ..models.lite_llm_metric_query_request import LiteLlmMetricQueryRequest
    from ..models.metronome_metric_query_request import MetronomeMetricQueryRequest
    from ..models.parquet_files_metric_query_request import (
        ParquetFilesMetricQueryRequest,
    )
    from ..models.snowflake_metric_query_request import SnowflakeMetricQueryRequest
    from ..models.tsuga_metric_query_request import TsugaMetricQueryRequest


T = TypeVar("T", bound="BusinessMetricSourceQueryRequest")


@_attrs_define
class BusinessMetricSourceQueryRequest:
    """
    Attributes:
        amplitude (AmplitudeMetricQueryRequest | None | Unset): An Amplitude query: the users of a project, or one
            event.
        aws (AwsMetricQueryRequest | None | Unset): An Amazon CloudWatch query: one metric's daily statistic, or an
            aggregate of many with Metrics Insights.
        big_query_table (BigQueryTableMetricQueryRequest | None | Unset): The columns of a BigQuery table.
        click_house_cloud (ClickHouseCloudMetricQueryRequest | None | Unset): A ClickHouse Cloud query endpoint.
        cursor (CursorMetricQueryRequest | None | Unset): A usage metric Cursor reports.
        datadog (DatadogMetricQueryRequest | None | Unset): A Datadog query: one metric, or the pipelines of CI
            Visibility.
        git_hub (GitHubMetricQueryRequest | None | Unset): A usage metric GitHub reports.
        gcp (GcpMetricQueryRequest | None | Unset): A Google Cloud Monitoring query: a time series by its filter, or
            PromQL.
        google_sheets (GoogleSheetsMetricQueryRequest | None | Unset): The columns of a sheet.
        langfuse (LangfuseMetricQueryRequest | None | Unset): The tokens or the cost Langfuse recorded, by feature.
        lite_llm (LiteLlmMetricQueryRequest | None | Unset): A usage metric a LiteLLM proxy reports.
        metronome (MetronomeMetricQueryRequest | None | Unset): What Metronome invoiced, or the usage it metered.
        parquet_files (None | ParquetFilesMetricQueryRequest | Unset): The columns of Parquet files.
        snowflake (None | SnowflakeMetricQueryRequest | Unset): The columns of a Snowflake table.
        tsuga (None | TsugaMetricQueryRequest | Unset): A Tsuga query over metrics, logs or traces.
        ai_usage (AiUsageMetricQueryRequest | None | Unset): The AI usage the workspace's own tools report.
    """

    amplitude: AmplitudeMetricQueryRequest | None | Unset = UNSET
    aws: AwsMetricQueryRequest | None | Unset = UNSET
    big_query_table: BigQueryTableMetricQueryRequest | None | Unset = UNSET
    click_house_cloud: ClickHouseCloudMetricQueryRequest | None | Unset = UNSET
    cursor: CursorMetricQueryRequest | None | Unset = UNSET
    datadog: DatadogMetricQueryRequest | None | Unset = UNSET
    git_hub: GitHubMetricQueryRequest | None | Unset = UNSET
    gcp: GcpMetricQueryRequest | None | Unset = UNSET
    google_sheets: GoogleSheetsMetricQueryRequest | None | Unset = UNSET
    langfuse: LangfuseMetricQueryRequest | None | Unset = UNSET
    lite_llm: LiteLlmMetricQueryRequest | None | Unset = UNSET
    metronome: MetronomeMetricQueryRequest | None | Unset = UNSET
    parquet_files: None | ParquetFilesMetricQueryRequest | Unset = UNSET
    snowflake: None | SnowflakeMetricQueryRequest | Unset = UNSET
    tsuga: None | TsugaMetricQueryRequest | Unset = UNSET
    ai_usage: AiUsageMetricQueryRequest | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.ai_usage_metric_query_request import AiUsageMetricQueryRequest
        from ..models.amplitude_metric_query_request import AmplitudeMetricQueryRequest
        from ..models.aws_metric_query_request import AwsMetricQueryRequest
        from ..models.big_query_table_metric_query_request import (
            BigQueryTableMetricQueryRequest,
        )
        from ..models.click_house_cloud_metric_query_request import (
            ClickHouseCloudMetricQueryRequest,
        )
        from ..models.cursor_metric_query_request import CursorMetricQueryRequest
        from ..models.datadog_metric_query_request import DatadogMetricQueryRequest
        from ..models.gcp_metric_query_request import GcpMetricQueryRequest
        from ..models.git_hub_metric_query_request import GitHubMetricQueryRequest
        from ..models.google_sheets_metric_query_request import (
            GoogleSheetsMetricQueryRequest,
        )
        from ..models.langfuse_metric_query_request import LangfuseMetricQueryRequest
        from ..models.lite_llm_metric_query_request import LiteLlmMetricQueryRequest
        from ..models.metronome_metric_query_request import MetronomeMetricQueryRequest
        from ..models.parquet_files_metric_query_request import (
            ParquetFilesMetricQueryRequest,
        )
        from ..models.snowflake_metric_query_request import SnowflakeMetricQueryRequest
        from ..models.tsuga_metric_query_request import TsugaMetricQueryRequest

        amplitude: dict[str, Any] | None | Unset
        if isinstance(self.amplitude, Unset):
            amplitude = UNSET
        elif isinstance(self.amplitude, (AmplitudeMetricQueryRequest, Mapping)):
            amplitude = sent_object("amplitude", self.amplitude)

        else:
            amplitude = self.amplitude

        aws: dict[str, Any] | None | Unset
        if isinstance(self.aws, Unset):
            aws = UNSET
        elif isinstance(self.aws, (AwsMetricQueryRequest, Mapping)):
            aws = sent_object("aws", self.aws)

        else:
            aws = self.aws

        big_query_table: dict[str, Any] | None | Unset
        if isinstance(self.big_query_table, Unset):
            big_query_table = UNSET
        elif isinstance(
            self.big_query_table, (BigQueryTableMetricQueryRequest, Mapping)
        ):
            big_query_table = sent_object("big_query_table", self.big_query_table)

        else:
            big_query_table = self.big_query_table

        click_house_cloud: dict[str, Any] | None | Unset
        if isinstance(self.click_house_cloud, Unset):
            click_house_cloud = UNSET
        elif isinstance(
            self.click_house_cloud, (ClickHouseCloudMetricQueryRequest, Mapping)
        ):
            click_house_cloud = sent_object("click_house_cloud", self.click_house_cloud)

        else:
            click_house_cloud = self.click_house_cloud

        cursor: dict[str, Any] | None | Unset
        if isinstance(self.cursor, Unset):
            cursor = UNSET
        elif isinstance(self.cursor, (CursorMetricQueryRequest, Mapping)):
            cursor = sent_object("cursor", self.cursor)

        else:
            cursor = self.cursor

        datadog: dict[str, Any] | None | Unset
        if isinstance(self.datadog, Unset):
            datadog = UNSET
        elif isinstance(self.datadog, (DatadogMetricQueryRequest, Mapping)):
            datadog = sent_object("datadog", self.datadog)

        else:
            datadog = self.datadog

        git_hub: dict[str, Any] | None | Unset
        if isinstance(self.git_hub, Unset):
            git_hub = UNSET
        elif isinstance(self.git_hub, (GitHubMetricQueryRequest, Mapping)):
            git_hub = sent_object("git_hub", self.git_hub)

        else:
            git_hub = self.git_hub

        gcp: dict[str, Any] | None | Unset
        if isinstance(self.gcp, Unset):
            gcp = UNSET
        elif isinstance(self.gcp, (GcpMetricQueryRequest, Mapping)):
            gcp = sent_object("gcp", self.gcp)

        else:
            gcp = self.gcp

        google_sheets: dict[str, Any] | None | Unset
        if isinstance(self.google_sheets, Unset):
            google_sheets = UNSET
        elif isinstance(self.google_sheets, (GoogleSheetsMetricQueryRequest, Mapping)):
            google_sheets = sent_object("google_sheets", self.google_sheets)

        else:
            google_sheets = self.google_sheets

        langfuse: dict[str, Any] | None | Unset
        if isinstance(self.langfuse, Unset):
            langfuse = UNSET
        elif isinstance(self.langfuse, (LangfuseMetricQueryRequest, Mapping)):
            langfuse = sent_object("langfuse", self.langfuse)

        else:
            langfuse = self.langfuse

        lite_llm: dict[str, Any] | None | Unset
        if isinstance(self.lite_llm, Unset):
            lite_llm = UNSET
        elif isinstance(self.lite_llm, (LiteLlmMetricQueryRequest, Mapping)):
            lite_llm = sent_object("lite_llm", self.lite_llm)

        else:
            lite_llm = self.lite_llm

        metronome: dict[str, Any] | None | Unset
        if isinstance(self.metronome, Unset):
            metronome = UNSET
        elif isinstance(self.metronome, (MetronomeMetricQueryRequest, Mapping)):
            metronome = sent_object("metronome", self.metronome)

        else:
            metronome = self.metronome

        parquet_files: dict[str, Any] | None | Unset
        if isinstance(self.parquet_files, Unset):
            parquet_files = UNSET
        elif isinstance(self.parquet_files, (ParquetFilesMetricQueryRequest, Mapping)):
            parquet_files = sent_object("parquet_files", self.parquet_files)

        else:
            parquet_files = self.parquet_files

        snowflake: dict[str, Any] | None | Unset
        if isinstance(self.snowflake, Unset):
            snowflake = UNSET
        elif isinstance(self.snowflake, (SnowflakeMetricQueryRequest, Mapping)):
            snowflake = sent_object("snowflake", self.snowflake)

        else:
            snowflake = self.snowflake

        tsuga: dict[str, Any] | None | Unset
        if isinstance(self.tsuga, Unset):
            tsuga = UNSET
        elif isinstance(self.tsuga, (TsugaMetricQueryRequest, Mapping)):
            tsuga = sent_object("tsuga", self.tsuga)

        else:
            tsuga = self.tsuga

        ai_usage: dict[str, Any] | None | Unset
        if isinstance(self.ai_usage, Unset):
            ai_usage = UNSET
        elif isinstance(self.ai_usage, (AiUsageMetricQueryRequest, Mapping)):
            ai_usage = sent_object("ai_usage", self.ai_usage)

        else:
            ai_usage = self.ai_usage

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if amplitude is not UNSET:
            field_dict["amplitude"] = amplitude
        if aws is not UNSET:
            field_dict["aws"] = aws
        if big_query_table is not UNSET:
            field_dict["bigQueryTable"] = big_query_table
        if click_house_cloud is not UNSET:
            field_dict["clickHouseCloud"] = click_house_cloud
        if cursor is not UNSET:
            field_dict["cursor"] = cursor
        if datadog is not UNSET:
            field_dict["datadog"] = datadog
        if git_hub is not UNSET:
            field_dict["gitHub"] = git_hub
        if gcp is not UNSET:
            field_dict["gcp"] = gcp
        if google_sheets is not UNSET:
            field_dict["googleSheets"] = google_sheets
        if langfuse is not UNSET:
            field_dict["langfuse"] = langfuse
        if lite_llm is not UNSET:
            field_dict["liteLlm"] = lite_llm
        if metronome is not UNSET:
            field_dict["metronome"] = metronome
        if parquet_files is not UNSET:
            field_dict["parquetFiles"] = parquet_files
        if snowflake is not UNSET:
            field_dict["snowflake"] = snowflake
        if tsuga is not UNSET:
            field_dict["tsuga"] = tsuga
        if ai_usage is not UNSET:
            field_dict["aiUsage"] = ai_usage

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ai_usage_metric_query_request import AiUsageMetricQueryRequest
        from ..models.amplitude_metric_query_request import AmplitudeMetricQueryRequest
        from ..models.aws_metric_query_request import AwsMetricQueryRequest
        from ..models.big_query_table_metric_query_request import (
            BigQueryTableMetricQueryRequest,
        )
        from ..models.click_house_cloud_metric_query_request import (
            ClickHouseCloudMetricQueryRequest,
        )
        from ..models.cursor_metric_query_request import CursorMetricQueryRequest
        from ..models.datadog_metric_query_request import DatadogMetricQueryRequest
        from ..models.gcp_metric_query_request import GcpMetricQueryRequest
        from ..models.git_hub_metric_query_request import GitHubMetricQueryRequest
        from ..models.google_sheets_metric_query_request import (
            GoogleSheetsMetricQueryRequest,
        )
        from ..models.langfuse_metric_query_request import LangfuseMetricQueryRequest
        from ..models.lite_llm_metric_query_request import LiteLlmMetricQueryRequest
        from ..models.metronome_metric_query_request import MetronomeMetricQueryRequest
        from ..models.parquet_files_metric_query_request import (
            ParquetFilesMetricQueryRequest,
        )
        from ..models.snowflake_metric_query_request import SnowflakeMetricQueryRequest
        from ..models.tsuga_metric_query_request import TsugaMetricQueryRequest

        d = dict(src_dict)

        def _parse_amplitude(
            data: object,
        ) -> AmplitudeMetricQueryRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                amplitude_type_0 = AmplitudeMetricQueryRequest.from_dict(data)

                return amplitude_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AmplitudeMetricQueryRequest | None | Unset, data)

        amplitude = _parse_amplitude(d.pop("amplitude", UNSET))

        def _parse_aws(data: object) -> AwsMetricQueryRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                aws_type_0 = AwsMetricQueryRequest.from_dict(data)

                return aws_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AwsMetricQueryRequest | None | Unset, data)

        aws = _parse_aws(d.pop("aws", UNSET))

        def _parse_big_query_table(
            data: object,
        ) -> BigQueryTableMetricQueryRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                big_query_table_type_0 = BigQueryTableMetricQueryRequest.from_dict(data)

                return big_query_table_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BigQueryTableMetricQueryRequest | None | Unset, data)

        big_query_table = _parse_big_query_table(d.pop("bigQueryTable", UNSET))

        def _parse_click_house_cloud(
            data: object,
        ) -> ClickHouseCloudMetricQueryRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                click_house_cloud_type_0 = ClickHouseCloudMetricQueryRequest.from_dict(
                    data
                )

                return click_house_cloud_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ClickHouseCloudMetricQueryRequest | None | Unset, data)

        click_house_cloud = _parse_click_house_cloud(d.pop("clickHouseCloud", UNSET))

        def _parse_cursor(data: object) -> CursorMetricQueryRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cursor_type_0 = CursorMetricQueryRequest.from_dict(data)

                return cursor_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CursorMetricQueryRequest | None | Unset, data)

        cursor = _parse_cursor(d.pop("cursor", UNSET))

        def _parse_datadog(data: object) -> DatadogMetricQueryRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                datadog_type_0 = DatadogMetricQueryRequest.from_dict(data)

                return datadog_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DatadogMetricQueryRequest | None | Unset, data)

        datadog = _parse_datadog(d.pop("datadog", UNSET))

        def _parse_git_hub(data: object) -> GitHubMetricQueryRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                git_hub_type_0 = GitHubMetricQueryRequest.from_dict(data)

                return git_hub_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GitHubMetricQueryRequest | None | Unset, data)

        git_hub = _parse_git_hub(d.pop("gitHub", UNSET))

        def _parse_gcp(data: object) -> GcpMetricQueryRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                gcp_type_0 = GcpMetricQueryRequest.from_dict(data)

                return gcp_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GcpMetricQueryRequest | None | Unset, data)

        gcp = _parse_gcp(d.pop("gcp", UNSET))

        def _parse_google_sheets(
            data: object,
        ) -> GoogleSheetsMetricQueryRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                google_sheets_type_0 = GoogleSheetsMetricQueryRequest.from_dict(data)

                return google_sheets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GoogleSheetsMetricQueryRequest | None | Unset, data)

        google_sheets = _parse_google_sheets(d.pop("googleSheets", UNSET))

        def _parse_langfuse(data: object) -> LangfuseMetricQueryRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                langfuse_type_0 = LangfuseMetricQueryRequest.from_dict(data)

                return langfuse_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LangfuseMetricQueryRequest | None | Unset, data)

        langfuse = _parse_langfuse(d.pop("langfuse", UNSET))

        def _parse_lite_llm(data: object) -> LiteLlmMetricQueryRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                lite_llm_type_0 = LiteLlmMetricQueryRequest.from_dict(data)

                return lite_llm_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LiteLlmMetricQueryRequest | None | Unset, data)

        lite_llm = _parse_lite_llm(d.pop("liteLlm", UNSET))

        def _parse_metronome(
            data: object,
        ) -> MetronomeMetricQueryRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metronome_type_0 = MetronomeMetricQueryRequest.from_dict(data)

                return metronome_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MetronomeMetricQueryRequest | None | Unset, data)

        metronome = _parse_metronome(d.pop("metronome", UNSET))

        def _parse_parquet_files(
            data: object,
        ) -> None | ParquetFilesMetricQueryRequest | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                parquet_files_type_0 = ParquetFilesMetricQueryRequest.from_dict(data)

                return parquet_files_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ParquetFilesMetricQueryRequest | Unset, data)

        parquet_files = _parse_parquet_files(d.pop("parquetFiles", UNSET))

        def _parse_snowflake(
            data: object,
        ) -> None | SnowflakeMetricQueryRequest | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                snowflake_type_0 = SnowflakeMetricQueryRequest.from_dict(data)

                return snowflake_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SnowflakeMetricQueryRequest | Unset, data)

        snowflake = _parse_snowflake(d.pop("snowflake", UNSET))

        def _parse_tsuga(data: object) -> None | TsugaMetricQueryRequest | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                tsuga_type_0 = TsugaMetricQueryRequest.from_dict(data)

                return tsuga_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TsugaMetricQueryRequest | Unset, data)

        tsuga = _parse_tsuga(d.pop("tsuga", UNSET))

        def _parse_ai_usage(data: object) -> AiUsageMetricQueryRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ai_usage_type_0 = AiUsageMetricQueryRequest.from_dict(data)

                return ai_usage_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AiUsageMetricQueryRequest | None | Unset, data)

        ai_usage = _parse_ai_usage(d.pop("aiUsage", UNSET))

        business_metric_source_query_request = cls(
            amplitude=amplitude,
            aws=aws,
            big_query_table=big_query_table,
            click_house_cloud=click_house_cloud,
            cursor=cursor,
            datadog=datadog,
            git_hub=git_hub,
            gcp=gcp,
            google_sheets=google_sheets,
            langfuse=langfuse,
            lite_llm=lite_llm,
            metronome=metronome,
            parquet_files=parquet_files,
            snowflake=snowflake,
            tsuga=tsuga,
            ai_usage=ai_usage,
        )

        return business_metric_source_query_request
