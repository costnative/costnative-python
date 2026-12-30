from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ConnectionTest")


@_attrs_define
class ConnectionTest:
    """
    Attributes:
        is_successful (bool): Whether the provider accepted the connection's credentials and settings.
        error_message (None | str): Why the test failed. Null when it passed.
        error_code (None | str): The cause of a failure a program can act on: `gcp_access_pending`, `aws_access_pending`
            or `azure_access_pending` while access you granted is still spreading at the provider, so a test a few minutes
            later can pass, or `provider_unreachable`. Null when the test passed, and for any other failure, which
            `error_message` explains.
        account_id (None | str): The provider's own ID of the account the credentials reach. Null when the test learned
            none.
    """

    is_successful: bool
    error_message: None | str
    error_code: None | str
    account_id: None | str

    def to_dict(self) -> dict[str, Any]:
        is_successful = self.is_successful

        error_message: None | str
        error_message = self.error_message

        error_code: None | str
        error_code = self.error_code

        account_id: None | str
        account_id = self.account_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "isSuccessful": is_successful,
                "errorMessage": error_message,
                "errorCode": error_code,
                "accountId": account_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        is_successful = d.pop("isSuccessful")

        def _parse_error_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error_message = _parse_error_message(d.pop("errorMessage"))

        def _parse_error_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error_code = _parse_error_code(d.pop("errorCode"))

        def _parse_account_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        account_id = _parse_account_id(d.pop("accountId"))

        connection_test = cls(
            is_successful=is_successful,
            error_message=error_message,
            error_code=error_code,
            account_id=account_id,
        )

        return connection_test
