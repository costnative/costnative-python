"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from ..models.invitation_role import InvitationRole
from ..models.invite_user_request import InviteUserRequest
from ..models.user import User
from ..models.user_page import UserPage
from ..types import UNSET, Unset

_GET: Operation[User] = Operation(
    "users.get", "GET", "/v1/users/{userId}", {200: User.from_dict}
)
_INVITE: Operation[User] = Operation(
    "users.invite", "POST", "/v1/users", {201: User.from_dict}, idempotent=True
)
_LIST: Operation[UserPage] = Operation(
    "users.list", "GET", "/v1/users", {200: UserPage.from_dict}, largest_page=100
)


class UsersResource(Resource):
    """The operations of ``client.users``."""

    def get(
        self,
        user_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> User:
        """Get user.

        Returns a member of the organization, or a pending invitation. Needs an organization token with
        `viewUsers`.

        It sends `GET /v1/users/{userId}`.

        Args:
            user_id: The member's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET, ids=(user_id,), timeout=timeout, response_info=response_info
        )

    def invite(
        self,
        *,
        email: str,
        first_name: str,
        last_name: str,
        role: InvitationRole,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> User:
        """Invite user.

        Invites a person to the organization by email as a viewer, editor or integration owner; the invitation
        stands for seven days. Owner is granted in the product, not by invitation. A person who is already a
        member, or suspended, is a conflict. The answer is the invited member, saved whether or not the email
        went out: invitationEmailStatus says sent or failed, and after failed the console can send the
        invitation again, while repeating this call is a conflict. Without viewUsers it holds the names the
        request gave, no lastLoginAt and, for a person invited back, the time of this invitation as createdAt.
        An organization sends at most 100 invitations in 24 hours, and one address at most 3; past either the
        call is refused with 429 and Retry-After. Needs an organization token with `inviteUser`.

        It sends `POST /v1/users`.

        Args:
            email: The email address the invitation goes to, which must be a valid one. It is stored and
                answered in lower case. At most 255 characters.
            first_name: The person's first name. At most 100 characters.
            last_name: The person's last name. At most 100 characters.
            role: The role in the organization the person joins with: `viewer`, `editor` or
                `integrationOwner`. An invitation never makes an Owner.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _INVITE,
            json=InviteUserRequest(
                email=email, first_name=first_name, last_name=last_name, role=role
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        include_removed: bool | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[User, UserPage]:
        """List users.

        Returns the organization's members and pending invitations, in the order they joined or were invited,
        earliest first. Needs an organization token with `viewUsers`.

        It sends `GET /v1/users`.

        Args:
            include_removed: Also list people removed from the organization; false when omitted.
            search: Lists only the items whose name or email address holds every word of the search, in any
                order, case ignored. A blank search lists every item; one longer than 200 characters is
                refused.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(
                _LIST,
                {
                    "includeRemoved": include_removed,
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )


class AsyncUsersResource(AsyncResource):
    """The operations of ``client.users``."""

    async def get(
        self,
        user_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> User:
        """Get user.

        Returns a member of the organization, or a pending invitation. Needs an organization token with
        `viewUsers`.

        It sends `GET /v1/users/{userId}`.

        Args:
            user_id: The member's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, ids=(user_id,), timeout=timeout, response_info=response_info
        )

    async def invite(
        self,
        *,
        email: str,
        first_name: str,
        last_name: str,
        role: InvitationRole,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> User:
        """Invite user.

        Invites a person to the organization by email as a viewer, editor or integration owner; the invitation
        stands for seven days. Owner is granted in the product, not by invitation. A person who is already a
        member, or suspended, is a conflict. The answer is the invited member, saved whether or not the email
        went out: invitationEmailStatus says sent or failed, and after failed the console can send the
        invitation again, while repeating this call is a conflict. Without viewUsers it holds the names the
        request gave, no lastLoginAt and, for a person invited back, the time of this invitation as createdAt.
        An organization sends at most 100 invitations in 24 hours, and one address at most 3; past either the
        call is refused with 429 and Retry-After. Needs an organization token with `inviteUser`.

        It sends `POST /v1/users`.

        Args:
            email: The email address the invitation goes to, which must be a valid one. It is stored and
                answered in lower case. At most 255 characters.
            first_name: The person's first name. At most 100 characters.
            last_name: The person's last name. At most 100 characters.
            role: The role in the organization the person joins with: `viewer`, `editor` or
                `integrationOwner`. An invitation never makes an Owner.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _INVITE,
            json=InviteUserRequest(
                email=email, first_name=first_name, last_name=last_name, role=role
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        include_removed: bool | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[User, UserPage]:
        """List users.

        Returns the organization's members and pending invitations, in the order they joined or were invited,
        earliest first. Needs an organization token with `viewUsers`.

        It sends `GET /v1/users`.

        Args:
            include_removed: Also list people removed from the organization; false when omitted.
            search: Lists only the items whose name or email address holds every word of the search, in any
                order, case ignored. A blank search lists every item; one longer than 200 characters is
                refused.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(
                _LIST,
                {
                    "includeRemoved": include_removed,
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )
