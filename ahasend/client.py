from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.accounts import Accounts
from .apis.api_keys import ApiKeys
from .apis.campaign_templates import CampaignTemplates
from .apis.campaigns import Campaigns
from .apis.contacts import Contacts
from .apis.domains import Domains
from .apis.email_api import EmailApi
from .apis.lists import Lists
from .apis.messages import Messages
from .apis.routes import Routes
from .apis.smtp_credentials import SmtpCredentials
from .apis.statistics import Statistics
from .apis.subaccounts import Subaccounts
from .apis.suppressions import Suppressions
from .apis.templates import Templates
from .apis.utility import Utility
from .apis.webhooks_api import WebhooksApi
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAhasendClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    BearerAuthScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AhasendClient(BaseAhasendClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        bearer_auth: str | Callable[[], str] | None = None,
        api_key: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AhasendClient/2.0.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "2.0.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if bearer_auth is None:
            bearer_auth = os.environ.get("AHASEND_BEARER_AUTH", "").strip() or None
        if api_key is None:
            api_key = os.environ.get("AHASEND_API_KEY", "").strip() or None
        self._auth = AuthSchemes(
            bearer_auth=(
                BearerAuthScheme(bearer_auth) if bearer_auth is not None else UnconfiguredAuthScheme("bearer_auth")
            ),
            api_key=(
                ApiKeyHeaderScheme("X-Api-Key", api_key) if api_key is not None else UnconfiguredAuthScheme("api_key")
            ),
        )

    @cached_property
    def api_keys(self) -> ApiKeys:
        return ApiKeys(self._raw_client, self._server, self._auth)

    @cached_property
    def accounts(self) -> Accounts:
        return Accounts(self._raw_client, self._server, self._auth)

    @cached_property
    def campaign_templates(self) -> CampaignTemplates:
        return CampaignTemplates(self._raw_client, self._server, self._auth)

    @cached_property
    def campaigns(self) -> Campaigns:
        return Campaigns(self._raw_client, self._server, self._auth)

    @cached_property
    def contacts(self) -> Contacts:
        return Contacts(self._raw_client, self._server, self._auth)

    @cached_property
    def domains(self) -> Domains:
        return Domains(self._raw_client, self._server, self._auth)

    @cached_property
    def email_api(self) -> EmailApi:
        return EmailApi(self._raw_client, self._server, self._auth)

    @cached_property
    def lists(self) -> Lists:
        return Lists(self._raw_client, self._server, self._auth)

    @cached_property
    def messages(self) -> Messages:
        return Messages(self._raw_client, self._server, self._auth)

    @cached_property
    def routes(self) -> Routes:
        return Routes(self._raw_client, self._server, self._auth)

    @cached_property
    def smtp_credentials(self) -> SmtpCredentials:
        return SmtpCredentials(self._raw_client, self._server, self._auth)

    @cached_property
    def statistics(self) -> Statistics:
        return Statistics(self._raw_client, self._server, self._auth)

    @cached_property
    def subaccounts(self) -> Subaccounts:
        return Subaccounts(self._raw_client, self._server, self._auth)

    @cached_property
    def suppressions(self) -> Suppressions:
        return Suppressions(self._raw_client, self._server, self._auth)

    @cached_property
    def templates(self) -> Templates:
        return Templates(self._raw_client, self._server, self._auth)

    @cached_property
    def utility(self) -> Utility:
        return Utility(self._raw_client, self._server, self._auth)

    @cached_property
    def webhooks_api(self) -> WebhooksApi:
        return WebhooksApi(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AhasendClient
