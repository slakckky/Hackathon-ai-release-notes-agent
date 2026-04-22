"""
Load credentials from the .env file.

Referenced CLAUDE.md section: "Data & access".
"""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class SapReleaseNotesCredentials:
    """S-User ID credentials for the SAP SuccessFactors Release Notes site."""

    url: str
    s_user_id: str
    password: str


@dataclass(frozen=True)
class SapSuccessFactorsCredentials:
    """OData credentials for extracting current configuration."""

    odata_url: str
    company_id: str
    username: str
    password: str


@dataclass(frozen=True)
class ShareNetCredentials:
    """ShareNet API credentials used to publish PowerPoint files."""

    api_url: str
    api_token: str


@dataclass(frozen=True)
class AzureOpenAICredentials:
    """Azure OpenAI credentials used for comparing release notes."""

    endpoint: str
    api_key: str
    deployment: str
    api_version: str


@dataclass(frozen=True)
class MicrosoftGraphCredentials:
    """Microsoft Graph credentials used for sending notification emails."""

    tenant_id: str
    client_id: str
    client_secret: str
    sender_upn: str


def _require(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


def load_sap_release_notes_credentials() -> SapReleaseNotesCredentials:
    return SapReleaseNotesCredentials(
        url=_require("SAP_RELEASE_NOTES_URL"),
        s_user_id=_require("SAP_RELEASE_NOTES_S_USER_ID"),
        password=_require("SAP_RELEASE_NOTES_PASSWORD"),
    )


def load_sap_successfactors_credentials() -> SapSuccessFactorsCredentials:
    return SapSuccessFactorsCredentials(
        odata_url=_require("SAP_SUCCESSFACTORS_ODATA_URL"),
        company_id=_require("SAP_SUCCESSFACTORS_COMPANY_ID"),
        username=_require("SAP_SUCCESSFACTORS_USERNAME"),
        password=_require("SAP_SUCCESSFACTORS_PASSWORD"),
    )


def load_sharenet_credentials() -> ShareNetCredentials:
    return ShareNetCredentials(
        api_url=_require("SHARENET_API_URL"),
        api_token=_require("SHARENET_API_TOKEN"),
    )


def load_azure_openai_credentials() -> AzureOpenAICredentials:
    return AzureOpenAICredentials(
        endpoint=_require("AZURE_OPENAI_ENDPOINT"),
        api_key=_require("AZURE_OPENAI_API_KEY"),
        deployment=_require("AZURE_OPENAI_DEPLOYMENT"),
        api_version=_require("AZURE_OPENAI_API_VERSION"),
    )


def load_microsoft_graph_credentials() -> MicrosoftGraphCredentials:
    return MicrosoftGraphCredentials(
        tenant_id=_require("MS_GRAPH_TENANT_ID"),
        client_id=_require("MS_GRAPH_CLIENT_ID"),
        client_secret=_require("MS_GRAPH_CLIENT_SECRET"),
        sender_upn=_require("MS_GRAPH_SENDER_UPN"),
    )
