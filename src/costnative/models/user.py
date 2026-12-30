from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant
from ..models.invitation_email_status import InvitationEmailStatus
from ..models.organization_role import OrganizationRole
from ..models.user_status import UserStatus

T = TypeVar("T", bound="User")


@_attrs_define
class User:
    """
    Attributes:
        id (str): The member's ID.
        email (str): The member's email address, in lower case.
        first_name (str): The member's first name.
        last_name (str): The member's last name.
        role (OrganizationRole | str): The member's role in the organization: `viewer`, `editor`, `integrationOwner` or
            `owner`.
        status (UserStatus | str): Where the user stands in the organization: `invited`, `active`, `suspended` or
            `removed`.
        created_at (datetime.datetime): When the user was added to the organization. For a person who was invited, that
            is when they were first invited, also after they were removed and invited back.
        last_login_at (datetime.datetime | None): When the member last signed in. Null when they never have, and in the
            answer to an invitation when the token may not view users (`viewUsers`).
        invitation_expires_at (datetime.datetime | None): When the invitation stops working. Null once the person has
            joined. A person removed before joining keeps the time of their last invitation.
        invitation_email_status (InvitationEmailStatus | str | None): Whether the invitation's email went out: `sent`,
            or `failed` when the member was saved but the mail server did not take the email. Inviting the person again is
            then a conflict; send the invitation again from the console, under Settings, Users. Only the answer to inviting
            a user says it. It is not kept, so it is null everywhere else.
    """

    id: str
    email: str
    first_name: str
    last_name: str
    role: OrganizationRole | str
    status: UserStatus | str
    created_at: datetime.datetime
    last_login_at: datetime.datetime | None
    invitation_expires_at: datetime.datetime | None
    invitation_email_status: InvitationEmailStatus | str | None

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        email = self.email

        first_name = self.first_name

        last_name = self.last_name

        role = self.role

        status = self.status

        created_at = sent_instant("created_at", self.created_at)

        last_login_at: None | str
        if isinstance(self.last_login_at, datetime.datetime):
            last_login_at = sent_instant("last_login_at", self.last_login_at)

        else:
            last_login_at = self.last_login_at

        invitation_expires_at: None | str
        if isinstance(self.invitation_expires_at, datetime.datetime):
            invitation_expires_at = sent_instant(
                "invitation_expires_at", self.invitation_expires_at
            )

        else:
            invitation_expires_at = self.invitation_expires_at

        invitation_email_status: None | str
        invitation_email_status = self.invitation_email_status

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "email": email,
                "firstName": first_name,
                "lastName": last_name,
                "role": role,
                "status": status,
                "createdAt": created_at,
                "lastLoginAt": last_login_at,
                "invitationExpiresAt": invitation_expires_at,
                "invitationEmailStatus": invitation_email_status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        email = d.pop("email")

        first_name = d.pop("firstName")

        last_name = d.pop("lastName")

        role = d.pop("role")

        status = d.pop("status")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_last_login_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_login_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_login_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_login_at = _parse_last_login_at(d.pop("lastLoginAt"))

        def _parse_invitation_expires_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invitation_expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return invitation_expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        invitation_expires_at = _parse_invitation_expires_at(
            d.pop("invitationExpiresAt")
        )

        def _parse_invitation_email_status(
            data: object,
        ) -> InvitationEmailStatus | str | None:
            if data is None:
                return data
            return cast(InvitationEmailStatus | str | None, data)

        invitation_email_status = _parse_invitation_email_status(
            d.pop("invitationEmailStatus")
        )

        user = cls(
            id=id,
            email=email,
            first_name=first_name,
            last_name=last_name,
            role=role,
            status=status,
            created_at=created_at,
            last_login_at=last_login_at,
            invitation_expires_at=invitation_expires_at,
            invitation_email_status=invitation_email_status,
        )

        return user
