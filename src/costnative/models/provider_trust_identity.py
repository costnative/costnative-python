from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.provider_key import ProviderKey

T = TypeVar("T", bound="ProviderTrustIdentity")


@_attrs_define
class ProviderTrustIdentity:
    """
    Attributes:
        provider (ProviderKey | str): The provider the identity is for, by its key.
        principal_arn (None | str): The ARN of the Costnative role that your IAM role must trust. For AWS, null for
            every other provider.
        external_id (None | str): The external ID your IAM role's trust policy must require. Each organization has its
            own. For AWS, null for every other provider.
        template_url (None | str): The address of the CloudFormation template that creates the role and the cost export.
            For AWS, where it is null when there is none to offer, and null for every other provider.
        region (None | str): The AWS region the template runs in and creates the cost export in. For AWS, null for every
            other provider.
        issuer (None | str): The issuer of the token Costnative signs in with, for your account to trust. Null for a
            provider that takes no federated credential.
        subject (None | str): The subject of the token. Each organization has its own. Null for a provider that takes no
            federated credential.
        audience (None | str): The audience of the token. Each provider has its own. Null for a provider that takes no
            federated credential.
        service_account_email (None | str): The email address of the service account. Share your Google Cloud billing
            export, BigQuery dataset or spreadsheet with it. A provider that matches the federated token on an address
            beside its subject answers it too. Null for every other provider.
        google_organization_id (None | str): Costnative's own Google Cloud organization ID, a number, to allow where
            your organization restricts sharing by domain. Null when it is not known, and for a provider outside Google.
        directory_customer_id (None | str): Costnative's own Google Workspace customer ID, to allow where your
            organization restricts sharing by domain. Null when it is not known, and for a provider outside Google.
    """

    provider: ProviderKey | str
    principal_arn: None | str
    external_id: None | str
    template_url: None | str
    region: None | str
    issuer: None | str
    subject: None | str
    audience: None | str
    service_account_email: None | str
    google_organization_id: None | str
    directory_customer_id: None | str

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        principal_arn: None | str
        principal_arn = self.principal_arn

        external_id: None | str
        external_id = self.external_id

        template_url: None | str
        template_url = self.template_url

        region: None | str
        region = self.region

        issuer: None | str
        issuer = self.issuer

        subject: None | str
        subject = self.subject

        audience: None | str
        audience = self.audience

        service_account_email: None | str
        service_account_email = self.service_account_email

        google_organization_id: None | str
        google_organization_id = self.google_organization_id

        directory_customer_id: None | str
        directory_customer_id = self.directory_customer_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "provider": provider,
                "principalArn": principal_arn,
                "externalId": external_id,
                "templateUrl": template_url,
                "region": region,
                "issuer": issuer,
                "subject": subject,
                "audience": audience,
                "serviceAccountEmail": service_account_email,
                "googleOrganizationId": google_organization_id,
                "directoryCustomerId": directory_customer_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        provider = d.pop("provider")

        def _parse_principal_arn(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        principal_arn = _parse_principal_arn(d.pop("principalArn"))

        def _parse_external_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_id = _parse_external_id(d.pop("externalId"))

        def _parse_template_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        template_url = _parse_template_url(d.pop("templateUrl"))

        def _parse_region(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        region = _parse_region(d.pop("region"))

        def _parse_issuer(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        issuer = _parse_issuer(d.pop("issuer"))

        def _parse_subject(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        subject = _parse_subject(d.pop("subject"))

        def _parse_audience(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        audience = _parse_audience(d.pop("audience"))

        def _parse_service_account_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_account_email = _parse_service_account_email(
            d.pop("serviceAccountEmail")
        )

        def _parse_google_organization_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        google_organization_id = _parse_google_organization_id(
            d.pop("googleOrganizationId")
        )

        def _parse_directory_customer_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        directory_customer_id = _parse_directory_customer_id(
            d.pop("directoryCustomerId")
        )

        provider_trust_identity = cls(
            provider=provider,
            principal_arn=principal_arn,
            external_id=external_id,
            template_url=template_url,
            region=region,
            issuer=issuer,
            subject=subject,
            audience=audience,
            service_account_email=service_account_email,
            google_organization_id=google_organization_id,
            directory_customer_id=directory_customer_id,
        )

        return provider_trust_identity
