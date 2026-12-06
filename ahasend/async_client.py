from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.accounts import AsyncAccounts
from .apis.api_keys import AsyncApiKeys
from .apis.campaign_templates import AsyncCampaignTemplates
from .apis.campaigns import AsyncCampaigns
from .apis.contacts import AsyncContacts
from .apis.domains import AsyncDomains
from .apis.email_api import AsyncEmailApi
from .apis.lists import AsyncLists
from .apis.messages import AsyncMessages
from .apis.routes import AsyncRoutes
from .apis.smtp_credentials import AsyncSmtpCredentials
from .apis.statistics import AsyncStatistics
from .apis.subaccounts import AsyncSubaccounts
from .apis.suppressions import AsyncSuppressions
from .apis.templates import AsyncTemplates
from .apis.utility import AsyncUtility
from .apis.webhooks_api import AsyncWebhooksApi
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAhasendClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncBearerAuthScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAhasendClient(BaseAhasendClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        bearer_auth: str | Callable[[], Awaitable[str]] | None = None,
        api_key: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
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
        self._auth = AsyncAuthSchemes(
            bearer_auth=(
                AsyncBearerAuthScheme(bearer_auth) if bearer_auth is not None else UnconfiguredAuthScheme("bearer_auth")
            ),
            api_key=(
                AsyncApiKeyHeaderScheme("X-Api-Key", api_key)
                if api_key is not None
                else UnconfiguredAuthScheme("api_key")
            ),
        )

    @cached_property
    def api_keys(self) -> AsyncApiKeys:
        return AsyncApiKeys(self._raw_client, self._server, self._auth)

    @cached_property
    def accounts(self) -> AsyncAccounts:
        return AsyncAccounts(self._raw_client, self._server, self._auth)

    @cached_property
    def campaign_templates(self) -> AsyncCampaignTemplates:
        return AsyncCampaignTemplates(self._raw_client, self._server, self._auth)

    @cached_property
    def campaigns(self) -> AsyncCampaigns:
        return AsyncCampaigns(self._raw_client, self._server, self._auth)

    @cached_property
    def contacts(self) -> AsyncContacts:
        return AsyncContacts(self._raw_client, self._server, self._auth)

    @cached_property
    def domains(self) -> AsyncDomains:
        return AsyncDomains(self._raw_client, self._server, self._auth)

    @cached_property
    def email_api(self) -> AsyncEmailApi:
        return AsyncEmailApi(self._raw_client, self._server, self._auth)

    @cached_property
    def lists(self) -> AsyncLists:
        return AsyncLists(self._raw_client, self._server, self._auth)

    @cached_property
    def messages(self) -> AsyncMessages:
        return AsyncMessages(self._raw_client, self._server, self._auth)

    @cached_property
    def routes(self) -> AsyncRoutes:
        return AsyncRoutes(self._raw_client, self._server, self._auth)

    @cached_property
    def smtp_credentials(self) -> AsyncSmtpCredentials:
        return AsyncSmtpCredentials(self._raw_client, self._server, self._auth)

    @cached_property
    def statistics(self) -> AsyncStatistics:
        return AsyncStatistics(self._raw_client, self._server, self._auth)

    @cached_property
    def subaccounts(self) -> AsyncSubaccounts:
        return AsyncSubaccounts(self._raw_client, self._server, self._auth)

    @cached_property
    def suppressions(self) -> AsyncSuppressions:
        return AsyncSuppressions(self._raw_client, self._server, self._auth)

    @cached_property
    def templates(self) -> AsyncTemplates:
        return AsyncTemplates(self._raw_client, self._server, self._auth)

    @cached_property
    def utility(self) -> AsyncUtility:
        return AsyncUtility(self._raw_client, self._server, self._auth)

    @cached_property
    def webhooks_api(self) -> AsyncWebhooksApi:
        return AsyncWebhooksApi(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAhasendClient
