# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Optional

import httpx

from ..types import (
    webhook_list_params,
    webhook_test_params,
    webhook_create_params,
    webhook_delete_params,
    webhook_update_params,
    webhook_list_events_params,
    webhook_rotate_secret_params,
    webhook_toggle_status_params,
)
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, SequenceNotStr, omit, not_given
from .._utils import path_template, maybe_transform, strip_not_given, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..pagination import SyncWebhooksPage, AsyncWebhooksPage, SyncWebhookEventsPage, AsyncWebhookEventsPage
from .._base_client import AsyncPaginator, make_request_options
from ..types.webhook_delivery import WebhookDelivery
from ..types.webhook_response import WebhookResponse
from ..types.api_response_webhook import APIResponseWebhook
from ..types.api_response_of_webhook_test import APIResponseOfWebhookTest
from ..types.api_response_of_webhook_secret import APIResponseOfWebhookSecret
from ..types.webhook_sender_profile_config_param import WebhookSenderProfileConfigParam
from ..types.api_response_of_webhook_event_types_list import APIResponseOfWebhookEventTypesList

__all__ = ["WebhooksResource", "AsyncWebhooksResource"]


class WebhooksResource(SyncAPIResource):
    """Delivery reports and inbound messages, pushed to you.

    Subscribe an endpoint to the event types you care about — `GET /v3/webhooks/event-types` lists them — and we POST each one as it happens, retrying on failure. Polling `GET /v3/messages/{id}` works and does not scale.

    **Verify the signature.** Every delivery is signed with your endpoint's secret; an unverified endpoint is one anybody can post to. `rotate-secret` replaces it, `test` sends a specimen event, and `GET /v3/webhooks/{id}/events` shows what we tried to deliver and what your endpoint answered — which is the first place to look when something appears to be missing.
    """

    @cached_property
    def with_raw_response(self) -> WebhooksResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sentdm/sent-dm-python#accessing-raw-response-data-eg-headers
        """
        return WebhooksResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> WebhooksResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sentdm/sent-dm-python#with_streaming_response
        """
        return WebhooksResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        agent_id: Optional[str] | Omit = omit,
        display_name: str | Omit = omit,
        endpoint_url: str | Omit = omit,
        event_filters: Optional[Dict[str, SequenceNotStr[str]]] | Omit = omit,
        event_types: SequenceNotStr[str] | Omit = omit,
        is_inheritable: bool | Omit = omit,
        retry_count: int | Omit = omit,
        sandbox: bool | Omit = omit,
        sender_profile: Optional[WebhookSenderProfileConfigParam] | Omit = omit,
        timeout_seconds: int | Omit = omit,
        webhook_version: Optional[int] | Omit = omit,
        idempotency_key: str | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseWebhook:
        """Creates a new webhook endpoint for the authenticated customer.

        Deliveries are
        signed with the webhook-id, webhook-timestamp and webhook-signature headers and
        retried on a fixed schedule. sender_profile, retry_count and timeout_seconds are
        accepted and ignored; an organization's webhook reaches its sender profiles
        through is_inheritable.

        Args:
          agent_id: One of your Sent agents: the webhook then receives only that agent's events, its
              agent events and the messages it sent or received, and is never inheritable:
              is_inheritable set with it is refused. Only the account the agent runs on can
              set it, and only on a version 2 webhook.

          endpoint_url: Supply an absolute HTTP or HTTPS URL.

          event_filters: Keys must be recognized customer event parents. Values are subtype lists.

          is_inheritable: Also delivers every sender profile's events to this webhook, at the same URL and
              with the same signing secret, and lets each profile see the webhook and read the
              events about itself. Off by default: the organization's own events only. Only an
              organization's version 2 webhook can set it.

          retry_count: Accepted and ignored: a webhook is retried on a fixed schedule.

          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          sender_profile: Request-only, accepted and ignored: the selection sender profile copies of a
              webhook once received.

          timeout_seconds: Accepted and ignored: the delivery timeout is fixed.

          webhook_version: Deprecated and ignored: every webhook is version 2.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {
            **strip_not_given(
                {
                    "Idempotency-Key": idempotency_key,
                    "x-profile-id": x_profile_id,
                }
            ),
            **(extra_headers or {}),
        }
        return self._post(
            "/v3/webhooks",
            body=maybe_transform(
                {
                    "agent_id": agent_id,
                    "display_name": display_name,
                    "endpoint_url": endpoint_url,
                    "event_filters": event_filters,
                    "event_types": event_types,
                    "is_inheritable": is_inheritable,
                    "retry_count": retry_count,
                    "sandbox": sandbox,
                    "sender_profile": sender_profile,
                    "timeout_seconds": timeout_seconds,
                    "webhook_version": webhook_version,
                },
                webhook_create_params.WebhookCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseWebhook,
        )

    def retrieve(
        self,
        id: str,
        *,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseWebhook:
        """
        Retrieves a single webhook by ID for the authenticated customer.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {**strip_not_given({"x-profile-id": x_profile_id}), **(extra_headers or {})}
        return self._get(
            path_template("/v3/webhooks/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseWebhook,
        )

    def update(
        self,
        id: str,
        *,
        display_name: str | Omit = omit,
        endpoint_url: str | Omit = omit,
        event_filters: Optional[Dict[str, SequenceNotStr[str]]] | Omit = omit,
        event_types: SequenceNotStr[str] | Omit = omit,
        is_inheritable: Optional[bool] | Omit = omit,
        retry_count: int | Omit = omit,
        sandbox: bool | Omit = omit,
        sender_profile: Optional[WebhookSenderProfileConfigParam] | Omit = omit,
        timeout_seconds: int | Omit = omit,
        idempotency_key: str | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseWebhook:
        """Updates an existing webhook for the authenticated customer.

        sender_profile,
        retry_count and timeout_seconds are accepted and ignored: a webhook reaches
        sender profiles through is_inheritable, and deliveries are retried on a fixed
        schedule.

        Args:
          endpoint_url: Supply an absolute HTTP or HTTPS URL.

          event_filters: Keys must be recognized customer event parents. Values are subtype lists.

          is_inheritable: Makes this webhook inheritable by the organization's sender profiles (see
              create), or stops it being inheritable. Omit or pass null to keep it as it is.
              Only a version 2 webhook can be inheritable, and never an agent's.

          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          sender_profile: Request-only, accepted and ignored: the selection sender profile copies of a
              webhook once received.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "Idempotency-Key": idempotency_key,
                    "x-profile-id": x_profile_id,
                }
            ),
            **(extra_headers or {}),
        }
        return self._put(
            path_template("/v3/webhooks/{id}", id=id),
            body=maybe_transform(
                {
                    "display_name": display_name,
                    "endpoint_url": endpoint_url,
                    "event_filters": event_filters,
                    "event_types": event_types,
                    "is_inheritable": is_inheritable,
                    "retry_count": retry_count,
                    "sandbox": sandbox,
                    "sender_profile": sender_profile,
                    "timeout_seconds": timeout_seconds,
                },
                webhook_update_params.WebhookUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseWebhook,
        )

    def list(
        self,
        *,
        agent_id: Optional[str] | Omit = omit,
        created_by_agent_id: Optional[str] | Omit = omit,
        is_active: Optional[bool] | Omit = omit,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        search: Optional[str] | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncWebhooksPage[WebhookResponse]:
        """
        Retrieves a paginated list of webhooks for the authenticated customer.

        Args:
          agent_id: Only the webhooks of this Sent agent.

          created_by_agent_id: Only webhooks this agent created. Use `none` for webhooks no agent created.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"x-profile-id": x_profile_id}), **(extra_headers or {})}
        return self._get_api_list(
            "/v3/webhooks",
            page=SyncWebhooksPage[WebhookResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "agent_id": agent_id,
                        "created_by_agent_id": created_by_agent_id,
                        "is_active": is_active,
                        "page": page,
                        "page_size": page_size,
                        "search": search,
                    },
                    webhook_list_params.WebhookListParams,
                ),
            ),
            model=WebhookResponse,
        )

    def delete(
        self,
        id: str,
        *,
        sandbox: bool | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Deletes a webhook you own.

        Omit the body for a live deletion. Set
        `sandbox: true` in an application/json body or use `?sandbox=true` to simulate.
        True in either place prevents deletion and returns 204 with `X-Sandbox: true`.
        Malformed JSON, unsupported body types and invalid or repeated sandbox query
        values are refused. Inherited webhooks return 409 CONFLICT_016. Use the owning
        organization's credentials.

        Args:
          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        extra_headers = {**strip_not_given({"x-profile-id": x_profile_id}), **(extra_headers or {})}
        return self._delete(
            path_template("/v3/webhooks/{id}", id=id),
            body=maybe_transform({"sandbox": sandbox}, webhook_delete_params.WebhookDeleteParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def list_event_types(
        self,
        *,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseOfWebhookEventTypesList:
        """
        Retrieves all available webhook event types that can be subscribed to.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"x-profile-id": x_profile_id}), **(extra_headers or {})}
        return self._get(
            "/v3/webhooks/event-types",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseOfWebhookEventTypesList,
        )

    def list_events(
        self,
        id: str,
        *,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        search: Optional[str] | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncWebhookEventsPage[WebhookDelivery]:
        """Pages through a window of up to 1,000 delivery events.

        Totals and `has_more`
        refer to that window. `event_data` can be null if the payload is no longer
        available. For an inheritable webhook, the organization can distinguish profiles
        by `payload.account_id`. Each profile sees only its own events.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {**strip_not_given({"x-profile-id": x_profile_id}), **(extra_headers or {})}
        return self._get_api_list(
            path_template("/v3/webhooks/{id}/events", id=id),
            page=SyncWebhookEventsPage[WebhookDelivery],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page": page,
                        "page_size": page_size,
                        "search": search,
                    },
                    webhook_list_events_params.WebhookListEventsParams,
                ),
            ),
            model=WebhookDelivery,
        )

    def rotate_secret(
        self,
        id: str,
        *,
        sandbox: bool | Omit = omit,
        idempotency_key: str | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseOfWebhookSecret:
        """Generates a new signing secret for a webhook you own.

        Update your receiver
        promptly and allow both secrets during the transition. Inherited webhooks return
        409 CONFLICT_016. Use the owning organization's credentials.

        Args:
          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "Idempotency-Key": idempotency_key,
                    "x-profile-id": x_profile_id,
                }
            ),
            **(extra_headers or {}),
        }
        return self._post(
            path_template("/v3/webhooks/{id}/rotate-secret", id=id),
            body=maybe_transform({"sandbox": sandbox}, webhook_rotate_secret_params.WebhookRotateSecretParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseOfWebhookSecret,
        )

    def test(
        self,
        id: str,
        *,
        event_type: str | Omit = omit,
        sandbox: bool | Omit = omit,
        idempotency_key: str | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseOfWebhookTest:
        """Sends a test event to the specified webhook endpoint to verify connectivity.

        A
        version 1 webhook is tested at once and the answer says whether it was
        delivered; a version 2 webhook's test is queued and delivered right after, and
        the answer says it was queued.

        Args:
          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "Idempotency-Key": idempotency_key,
                    "x-profile-id": x_profile_id,
                }
            ),
            **(extra_headers or {}),
        }
        return self._post(
            path_template("/v3/webhooks/{id}/test", id=id),
            body=maybe_transform(
                {
                    "event_type": event_type,
                    "sandbox": sandbox,
                },
                webhook_test_params.WebhookTestParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseOfWebhookTest,
        )

    def toggle_status(
        self,
        id: str,
        *,
        is_active: bool | Omit = omit,
        sandbox: bool | Omit = omit,
        idempotency_key: str | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseWebhook:
        """Activates or deactivates a webhook you own.

        Inherited webhooks return 409
        CONFLICT_016. Use the owning organization's credentials.

        Args:
          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "Idempotency-Key": idempotency_key,
                    "x-profile-id": x_profile_id,
                }
            ),
            **(extra_headers or {}),
        }
        return self._patch(
            path_template("/v3/webhooks/{id}/toggle-status", id=id),
            body=maybe_transform(
                {
                    "is_active": is_active,
                    "sandbox": sandbox,
                },
                webhook_toggle_status_params.WebhookToggleStatusParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseWebhook,
        )


class AsyncWebhooksResource(AsyncAPIResource):
    """Delivery reports and inbound messages, pushed to you.

    Subscribe an endpoint to the event types you care about — `GET /v3/webhooks/event-types` lists them — and we POST each one as it happens, retrying on failure. Polling `GET /v3/messages/{id}` works and does not scale.

    **Verify the signature.** Every delivery is signed with your endpoint's secret; an unverified endpoint is one anybody can post to. `rotate-secret` replaces it, `test` sends a specimen event, and `GET /v3/webhooks/{id}/events` shows what we tried to deliver and what your endpoint answered — which is the first place to look when something appears to be missing.
    """

    @cached_property
    def with_raw_response(self) -> AsyncWebhooksResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sentdm/sent-dm-python#accessing-raw-response-data-eg-headers
        """
        return AsyncWebhooksResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncWebhooksResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sentdm/sent-dm-python#with_streaming_response
        """
        return AsyncWebhooksResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        agent_id: Optional[str] | Omit = omit,
        display_name: str | Omit = omit,
        endpoint_url: str | Omit = omit,
        event_filters: Optional[Dict[str, SequenceNotStr[str]]] | Omit = omit,
        event_types: SequenceNotStr[str] | Omit = omit,
        is_inheritable: bool | Omit = omit,
        retry_count: int | Omit = omit,
        sandbox: bool | Omit = omit,
        sender_profile: Optional[WebhookSenderProfileConfigParam] | Omit = omit,
        timeout_seconds: int | Omit = omit,
        webhook_version: Optional[int] | Omit = omit,
        idempotency_key: str | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseWebhook:
        """Creates a new webhook endpoint for the authenticated customer.

        Deliveries are
        signed with the webhook-id, webhook-timestamp and webhook-signature headers and
        retried on a fixed schedule. sender_profile, retry_count and timeout_seconds are
        accepted and ignored; an organization's webhook reaches its sender profiles
        through is_inheritable.

        Args:
          agent_id: One of your Sent agents: the webhook then receives only that agent's events, its
              agent events and the messages it sent or received, and is never inheritable:
              is_inheritable set with it is refused. Only the account the agent runs on can
              set it, and only on a version 2 webhook.

          endpoint_url: Supply an absolute HTTP or HTTPS URL.

          event_filters: Keys must be recognized customer event parents. Values are subtype lists.

          is_inheritable: Also delivers every sender profile's events to this webhook, at the same URL and
              with the same signing secret, and lets each profile see the webhook and read the
              events about itself. Off by default: the organization's own events only. Only an
              organization's version 2 webhook can set it.

          retry_count: Accepted and ignored: a webhook is retried on a fixed schedule.

          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          sender_profile: Request-only, accepted and ignored: the selection sender profile copies of a
              webhook once received.

          timeout_seconds: Accepted and ignored: the delivery timeout is fixed.

          webhook_version: Deprecated and ignored: every webhook is version 2.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {
            **strip_not_given(
                {
                    "Idempotency-Key": idempotency_key,
                    "x-profile-id": x_profile_id,
                }
            ),
            **(extra_headers or {}),
        }
        return await self._post(
            "/v3/webhooks",
            body=await async_maybe_transform(
                {
                    "agent_id": agent_id,
                    "display_name": display_name,
                    "endpoint_url": endpoint_url,
                    "event_filters": event_filters,
                    "event_types": event_types,
                    "is_inheritable": is_inheritable,
                    "retry_count": retry_count,
                    "sandbox": sandbox,
                    "sender_profile": sender_profile,
                    "timeout_seconds": timeout_seconds,
                    "webhook_version": webhook_version,
                },
                webhook_create_params.WebhookCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseWebhook,
        )

    async def retrieve(
        self,
        id: str,
        *,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseWebhook:
        """
        Retrieves a single webhook by ID for the authenticated customer.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {**strip_not_given({"x-profile-id": x_profile_id}), **(extra_headers or {})}
        return await self._get(
            path_template("/v3/webhooks/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseWebhook,
        )

    async def update(
        self,
        id: str,
        *,
        display_name: str | Omit = omit,
        endpoint_url: str | Omit = omit,
        event_filters: Optional[Dict[str, SequenceNotStr[str]]] | Omit = omit,
        event_types: SequenceNotStr[str] | Omit = omit,
        is_inheritable: Optional[bool] | Omit = omit,
        retry_count: int | Omit = omit,
        sandbox: bool | Omit = omit,
        sender_profile: Optional[WebhookSenderProfileConfigParam] | Omit = omit,
        timeout_seconds: int | Omit = omit,
        idempotency_key: str | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseWebhook:
        """Updates an existing webhook for the authenticated customer.

        sender_profile,
        retry_count and timeout_seconds are accepted and ignored: a webhook reaches
        sender profiles through is_inheritable, and deliveries are retried on a fixed
        schedule.

        Args:
          endpoint_url: Supply an absolute HTTP or HTTPS URL.

          event_filters: Keys must be recognized customer event parents. Values are subtype lists.

          is_inheritable: Makes this webhook inheritable by the organization's sender profiles (see
              create), or stops it being inheritable. Omit or pass null to keep it as it is.
              Only a version 2 webhook can be inheritable, and never an agent's.

          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          sender_profile: Request-only, accepted and ignored: the selection sender profile copies of a
              webhook once received.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "Idempotency-Key": idempotency_key,
                    "x-profile-id": x_profile_id,
                }
            ),
            **(extra_headers or {}),
        }
        return await self._put(
            path_template("/v3/webhooks/{id}", id=id),
            body=await async_maybe_transform(
                {
                    "display_name": display_name,
                    "endpoint_url": endpoint_url,
                    "event_filters": event_filters,
                    "event_types": event_types,
                    "is_inheritable": is_inheritable,
                    "retry_count": retry_count,
                    "sandbox": sandbox,
                    "sender_profile": sender_profile,
                    "timeout_seconds": timeout_seconds,
                },
                webhook_update_params.WebhookUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseWebhook,
        )

    def list(
        self,
        *,
        agent_id: Optional[str] | Omit = omit,
        created_by_agent_id: Optional[str] | Omit = omit,
        is_active: Optional[bool] | Omit = omit,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        search: Optional[str] | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[WebhookResponse, AsyncWebhooksPage[WebhookResponse]]:
        """
        Retrieves a paginated list of webhooks for the authenticated customer.

        Args:
          agent_id: Only the webhooks of this Sent agent.

          created_by_agent_id: Only webhooks this agent created. Use `none` for webhooks no agent created.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"x-profile-id": x_profile_id}), **(extra_headers or {})}
        return self._get_api_list(
            "/v3/webhooks",
            page=AsyncWebhooksPage[WebhookResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "agent_id": agent_id,
                        "created_by_agent_id": created_by_agent_id,
                        "is_active": is_active,
                        "page": page,
                        "page_size": page_size,
                        "search": search,
                    },
                    webhook_list_params.WebhookListParams,
                ),
            ),
            model=WebhookResponse,
        )

    async def delete(
        self,
        id: str,
        *,
        sandbox: bool | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Deletes a webhook you own.

        Omit the body for a live deletion. Set
        `sandbox: true` in an application/json body or use `?sandbox=true` to simulate.
        True in either place prevents deletion and returns 204 with `X-Sandbox: true`.
        Malformed JSON, unsupported body types and invalid or repeated sandbox query
        values are refused. Inherited webhooks return 409 CONFLICT_016. Use the owning
        organization's credentials.

        Args:
          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        extra_headers = {**strip_not_given({"x-profile-id": x_profile_id}), **(extra_headers or {})}
        return await self._delete(
            path_template("/v3/webhooks/{id}", id=id),
            body=await async_maybe_transform({"sandbox": sandbox}, webhook_delete_params.WebhookDeleteParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def list_event_types(
        self,
        *,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseOfWebhookEventTypesList:
        """
        Retrieves all available webhook event types that can be subscribed to.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"x-profile-id": x_profile_id}), **(extra_headers or {})}
        return await self._get(
            "/v3/webhooks/event-types",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseOfWebhookEventTypesList,
        )

    def list_events(
        self,
        id: str,
        *,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        search: Optional[str] | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[WebhookDelivery, AsyncWebhookEventsPage[WebhookDelivery]]:
        """Pages through a window of up to 1,000 delivery events.

        Totals and `has_more`
        refer to that window. `event_data` can be null if the payload is no longer
        available. For an inheritable webhook, the organization can distinguish profiles
        by `payload.account_id`. Each profile sees only its own events.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {**strip_not_given({"x-profile-id": x_profile_id}), **(extra_headers or {})}
        return self._get_api_list(
            path_template("/v3/webhooks/{id}/events", id=id),
            page=AsyncWebhookEventsPage[WebhookDelivery],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page": page,
                        "page_size": page_size,
                        "search": search,
                    },
                    webhook_list_events_params.WebhookListEventsParams,
                ),
            ),
            model=WebhookDelivery,
        )

    async def rotate_secret(
        self,
        id: str,
        *,
        sandbox: bool | Omit = omit,
        idempotency_key: str | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseOfWebhookSecret:
        """Generates a new signing secret for a webhook you own.

        Update your receiver
        promptly and allow both secrets during the transition. Inherited webhooks return
        409 CONFLICT_016. Use the owning organization's credentials.

        Args:
          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "Idempotency-Key": idempotency_key,
                    "x-profile-id": x_profile_id,
                }
            ),
            **(extra_headers or {}),
        }
        return await self._post(
            path_template("/v3/webhooks/{id}/rotate-secret", id=id),
            body=await async_maybe_transform(
                {"sandbox": sandbox}, webhook_rotate_secret_params.WebhookRotateSecretParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseOfWebhookSecret,
        )

    async def test(
        self,
        id: str,
        *,
        event_type: str | Omit = omit,
        sandbox: bool | Omit = omit,
        idempotency_key: str | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseOfWebhookTest:
        """Sends a test event to the specified webhook endpoint to verify connectivity.

        A
        version 1 webhook is tested at once and the answer says whether it was
        delivered; a version 2 webhook's test is queued and delivered right after, and
        the answer says it was queued.

        Args:
          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "Idempotency-Key": idempotency_key,
                    "x-profile-id": x_profile_id,
                }
            ),
            **(extra_headers or {}),
        }
        return await self._post(
            path_template("/v3/webhooks/{id}/test", id=id),
            body=await async_maybe_transform(
                {
                    "event_type": event_type,
                    "sandbox": sandbox,
                },
                webhook_test_params.WebhookTestParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseOfWebhookTest,
        )

    async def toggle_status(
        self,
        id: str,
        *,
        is_active: bool | Omit = omit,
        sandbox: bool | Omit = omit,
        idempotency_key: str | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseWebhook:
        """Activates or deactivates a webhook you own.

        Inherited webhooks return 409
        CONFLICT_016. Use the owning organization's credentials.

        Args:
          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "Idempotency-Key": idempotency_key,
                    "x-profile-id": x_profile_id,
                }
            ),
            **(extra_headers or {}),
        }
        return await self._patch(
            path_template("/v3/webhooks/{id}/toggle-status", id=id),
            body=await async_maybe_transform(
                {
                    "is_active": is_active,
                    "sandbox": sandbox,
                },
                webhook_toggle_status_params.WebhookToggleStatusParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseWebhook,
        )


class WebhooksResourceWithRawResponse:
    def __init__(self, webhooks: WebhooksResource) -> None:
        self._webhooks = webhooks

        self.create = to_raw_response_wrapper(
            webhooks.create,
        )
        self.retrieve = to_raw_response_wrapper(
            webhooks.retrieve,
        )
        self.update = to_raw_response_wrapper(
            webhooks.update,
        )
        self.list = to_raw_response_wrapper(
            webhooks.list,
        )
        self.delete = to_raw_response_wrapper(
            webhooks.delete,
        )
        self.list_event_types = to_raw_response_wrapper(
            webhooks.list_event_types,
        )
        self.list_events = to_raw_response_wrapper(
            webhooks.list_events,
        )
        self.rotate_secret = to_raw_response_wrapper(
            webhooks.rotate_secret,
        )
        self.test = to_raw_response_wrapper(
            webhooks.test,
        )
        self.toggle_status = to_raw_response_wrapper(
            webhooks.toggle_status,
        )


class AsyncWebhooksResourceWithRawResponse:
    def __init__(self, webhooks: AsyncWebhooksResource) -> None:
        self._webhooks = webhooks

        self.create = async_to_raw_response_wrapper(
            webhooks.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            webhooks.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            webhooks.update,
        )
        self.list = async_to_raw_response_wrapper(
            webhooks.list,
        )
        self.delete = async_to_raw_response_wrapper(
            webhooks.delete,
        )
        self.list_event_types = async_to_raw_response_wrapper(
            webhooks.list_event_types,
        )
        self.list_events = async_to_raw_response_wrapper(
            webhooks.list_events,
        )
        self.rotate_secret = async_to_raw_response_wrapper(
            webhooks.rotate_secret,
        )
        self.test = async_to_raw_response_wrapper(
            webhooks.test,
        )
        self.toggle_status = async_to_raw_response_wrapper(
            webhooks.toggle_status,
        )


class WebhooksResourceWithStreamingResponse:
    def __init__(self, webhooks: WebhooksResource) -> None:
        self._webhooks = webhooks

        self.create = to_streamed_response_wrapper(
            webhooks.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            webhooks.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            webhooks.update,
        )
        self.list = to_streamed_response_wrapper(
            webhooks.list,
        )
        self.delete = to_streamed_response_wrapper(
            webhooks.delete,
        )
        self.list_event_types = to_streamed_response_wrapper(
            webhooks.list_event_types,
        )
        self.list_events = to_streamed_response_wrapper(
            webhooks.list_events,
        )
        self.rotate_secret = to_streamed_response_wrapper(
            webhooks.rotate_secret,
        )
        self.test = to_streamed_response_wrapper(
            webhooks.test,
        )
        self.toggle_status = to_streamed_response_wrapper(
            webhooks.toggle_status,
        )


class AsyncWebhooksResourceWithStreamingResponse:
    def __init__(self, webhooks: AsyncWebhooksResource) -> None:
        self._webhooks = webhooks

        self.create = async_to_streamed_response_wrapper(
            webhooks.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            webhooks.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            webhooks.update,
        )
        self.list = async_to_streamed_response_wrapper(
            webhooks.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            webhooks.delete,
        )
        self.list_event_types = async_to_streamed_response_wrapper(
            webhooks.list_event_types,
        )
        self.list_events = async_to_streamed_response_wrapper(
            webhooks.list_events,
        )
        self.rotate_secret = async_to_streamed_response_wrapper(
            webhooks.rotate_secret,
        )
        self.test = async_to_streamed_response_wrapper(
            webhooks.test,
        )
        self.toggle_status = async_to_streamed_response_wrapper(
            webhooks.toggle_status,
        )
