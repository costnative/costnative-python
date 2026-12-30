from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.api_token_capability import ApiTokenCapability
from ..models.api_token_type import ApiTokenType

T = TypeVar("T", bound="Me")


@_attrs_define
class Me:
    """
    Attributes:
        organization_id (str): The organization the token belongs to.
        workspace_id (None | str): The workspace the token is limited to. Null for a token of the whole organization.
        default_workspace_id (None | str): The workspace to use when none is named. For a workspace token it is its own.
            For an organization token it is its creator's default while they are an active member who can view it, otherwise
            the oldest workspace the token reaches. For a service token, which belongs to the organization and to no person,
            it is always the oldest. Null when there is none.
        token_type (ApiTokenType | str): What the token reaches: an `organization`, one `workspace`, or one Kubernetes
            `cluster` it reports for.
        token_name (str): The token's name.
        cluster_id (None | str): The Kubernetes cluster a cluster token reports for, as its agent names it. Null for
            every other token.
        capabilities (list[ApiTokenCapability | str]): What the token can do now. It leaves out what the token's creator
            can no longer do themselves in any workspace the token reaches, and what only an Owner can do once they are
            none.
        is_agent_write_allowed (bool): Whether the organization lets AI agents change objects. When `false`, a request
            with the `Agent-Client` header can only read, whatever the token can do, and any other is refused with
            `agent_writes_disabled`.
        console_url (str): The address of Costnative in the browser, without a slash at the end. Add a path such as
            `/cost-reports/{id}` to link to an object.
    """

    organization_id: str
    workspace_id: None | str
    default_workspace_id: None | str
    token_type: ApiTokenType | str
    token_name: str
    cluster_id: None | str
    capabilities: list[ApiTokenCapability | str]
    is_agent_write_allowed: bool
    console_url: str

    def to_dict(self) -> dict[str, Any]:
        organization_id = self.organization_id

        workspace_id: None | str
        workspace_id = self.workspace_id

        default_workspace_id: None | str
        default_workspace_id = self.default_workspace_id

        token_type = self.token_type

        token_name = self.token_name

        cluster_id: None | str
        cluster_id = self.cluster_id

        capabilities = self.capabilities

        is_agent_write_allowed = self.is_agent_write_allowed

        console_url = self.console_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "organizationId": organization_id,
                "workspaceId": workspace_id,
                "defaultWorkspaceId": default_workspace_id,
                "tokenType": token_type,
                "tokenName": token_name,
                "clusterId": cluster_id,
                "capabilities": capabilities,
                "isAgentWriteAllowed": is_agent_write_allowed,
                "consoleUrl": console_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        organization_id = d.pop("organizationId")

        def _parse_workspace_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        workspace_id = _parse_workspace_id(d.pop("workspaceId"))

        def _parse_default_workspace_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        default_workspace_id = _parse_default_workspace_id(d.pop("defaultWorkspaceId"))

        token_type = d.pop("tokenType")

        token_name = d.pop("tokenName")

        def _parse_cluster_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cluster_id = _parse_cluster_id(d.pop("clusterId"))

        capabilities = cast(list[ApiTokenCapability | str], d.pop("capabilities"))

        is_agent_write_allowed = d.pop("isAgentWriteAllowed")

        console_url = d.pop("consoleUrl")

        me = cls(
            organization_id=organization_id,
            workspace_id=workspace_id,
            default_workspace_id=default_workspace_id,
            token_type=token_type,
            token_name=token_name,
            cluster_id=cluster_id,
            capabilities=capabilities,
            is_agent_write_allowed=is_agent_write_allowed,
            console_url=console_url,
        )

        return me
