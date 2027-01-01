# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from datetime import datetime

import httpx

from ..types import message_send_params, message_cancel_params, message_resend_params
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from .._utils import path_template, maybe_transform, strip_not_given, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.template_ref_param import TemplateRefParam
from ..types.message_send_response import MessageSendResponse
from ..types.api_response_of_message import APIResponseOfMessage
from ..types.message_channel_options_param import MessageChannelOptionsParam
from ..types.api_response_of_cancelled_message import APIResponseOfCancelledMessage
from ..types.api_response_of_message_activities import APIResponseOfMessageActivities

__all__ = ["MessagesResource", "AsyncMessagesResource"]


class MessagesResource(SyncAPIResource):
    """Send a message and follow what happened to it.

    One endpoint sends on any channel: pass `channel: "sent"` and we pick between SMS, WhatsApp and RCS per recipient using your routing rules, or name a channel to pin it. A send is accepted asynchronously — `POST /v3/messages` returns an id, and delivery is reported through `GET /v3/messages/{id}`, its activities, or a webhook.

    **A message needs a sender.** What you can send, where, and at what cost is decided by the markets under **Channels**. A `202` can be followed by a routing failure if there is no sender for the destination. Check the individual message status.

    **A message can be resent.** `POST /v3/messages/{id}/resend` sends a finished message — typically one BLOCKED for insufficient balance — again, as a new message with its own id. It is a new send, not a free retry: every policy runs again, the new message is billed, and its status webhooks fire for its own id. A FILTERED message is never resendable.

    **A scheduled message can be called off.** `POST /v3/messages/{id}/cancel` cancels a send you scheduled with `scheduled_at`, as long as it has not been released yet. Cancelling is free, fires `message.cancelled`, and is final — a cancelled message cannot be resent.
    """

    @cached_property
    def with_raw_response(self) -> MessagesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sentdm/sent-dm-python#accessing-raw-response-data-eg-headers
        """
        return MessagesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> MessagesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sentdm/sent-dm-python#with_streaming_response
        """
        return MessagesResourceWithStreamingResponse(self)

    def cancel(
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
    ) -> APIResponseOfCancelledMessage:
        """
        Calls off a message you scheduled with `scheduled_at`, before it is released for
        sending. The message moves to `CANCELLED`, which is terminal, and it is never
        sent.

        **Only a SCHEDULED message can be cancelled.** A message that has already been
        released — queued, in flight, or finished — returns 409. The release sweeper
        runs continuously, so a cancellation sent within about a minute of the scheduled
        instant can lose that race and be refused; cancel with time to spare.

        **One message per call.** A send to many recipients, or on several channels,
        becomes one message per recipient × channel, each with its own id; cancel the
        ones you want stopped. There is no bulk cancellation.

        **Cancelling is free**, and nothing was charged for the hold in the first place
        — a scheduled message is only priced and billed at release.

        **The `message.cancelled` event** carries the original `scheduled_at`. Repeating
        the cancellation returns `200` without creating another event. Webhook delivery
        can retry. `Idempotency-Key` is honoured.

        A cancelled message cannot be resent — send a new one.

        The response is the message itself, in the same shape `GET /v3/messages/{id}`
        returns, so the `status` you read back is the one now stored on the row, and
        `scheduled_at` is the time it would have gone out. `GET /v3/messages/{id}` keeps
        reporting both afterwards.

        Sent writes CANCELLED before reading the timeline, so the returned `events`
        includes the cancellation. A separate cached message lookup can briefly show the
        previous state.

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
            path_template("/v3/messages/{id}/cancel", id=id),
            body=maybe_transform({"sandbox": sandbox}, message_cancel_params.MessageCancelParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseOfCancelledMessage,
        )

    def resend(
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
    ) -> MessageSendResponse:
        """
        Resends a message you already sent, as a new message, without rebuilding the
        request. The typical use is recovering a BLOCKED message — for example one
        refused for insufficient balance — after the account has been topped up.

        **A resend is a new message.** It gets its own message id, returned in
        `recipients[0].message_id`, with its own status, delivery attempts and charge.
        The message you resent is left exactly as it was. Each accepted resend is
        billed; a client that resends on every failure is charged on every loop.

        **Every policy runs again.** The resend goes back through the full send pipeline
        — consent, balance, KYC and channel quota, template approval, quiet hours and
        channel health — so it can land on BLOCKED, FILTERED or SCHEDULED again rather
        than being sent, exactly as a fresh send would. Status webhooks (message.queued,
        message.sent, message.delivered, message.blocked, message.filtered,
        message.failed) fire for the new message id.

        **What can be resent.** A message in a terminal state — DELIVERED, FAILED, READ
        or BLOCKED — or one stuck at SENT for more than 15 minutes. A FILTERED message
        can never be resent: the recipient opted out or a routing rule refused the send.
        A message still in flight (QUEUED, PROCESSED, ROUTED), held for quiet hours
        (SCHEDULED), or SENT less than 15 minutes ago returns 409. A message can be
        resent more than once, one resend at a time: while an earlier resend of it is
        still in flight, a new resend returns 409. Each accepted resend is another new
        message. A resend can itself be resent; the new message's parent is still the
        original.

        The resend keeps the channel the message was originally requested on; the
        channel cannot be changed on a resend. To change channels, send a new message.
        An identical retry with the same `Idempotency-Key` can replay a stored success.
        Check the outcome before retrying to avoid duplicate sends.

        The response has the same shape as `POST /v3/messages`: `recipients` has a
        single entry whose `message_id` is the new message's id.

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
            path_template("/v3/messages/{id}/resend", id=id),
            body=maybe_transform({"sandbox": sandbox}, message_resend_params.MessageResendParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageSendResponse,
        )

    def retrieve_activities(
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
    ) -> APIResponseOfMessageActivities:
        """Retrieves the activity log for a specific message.

        Activities track the message
        lifecycle including acceptance, processing, sending, delivery, and any errors.
        Only the newest entry per status is returned, including SCHEDULED, CANCELLED,
        FILTERED and BLOCKED. SCHEDULED and CANCELLED can carry scheduled_at, the latest
        hold's due time. Prices are message totals repeated on each activity.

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
            path_template("/v3/messages/{id}/activities", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseOfMessageActivities,
        )

    def retrieve_status(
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
    ) -> APIResponseOfMessage:
        """Retrieves the current status and details of a message by ID.

        Includes delivery
        status, timestamps, and error information if applicable. A message that is or
        was held for a later time (a send you scheduled with scheduled_at, a quiet-hours
        hold, or a message you cancelled while it was held) is returned as a
        ScheduledMessageResponse: the same fields plus scheduled_at, the instant it is
        held for in UTC — or, on a CANCELLED message, the instant that was called off. A
        message sent immediately has no scheduled_at key.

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
            path_template("/v3/messages/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseOfMessage,
        )

    def send(
        self,
        *,
        agent_id: Optional[str] | Omit = omit,
        channel: Optional[SequenceNotStr[str]] | Omit = omit,
        channels: Optional[Dict[str, Iterable[MessageChannelOptionsParam]]] | Omit = omit,
        media_urls: Optional[SequenceNotStr[str]] | Omit = omit,
        sandbox: bool | Omit = omit,
        scheduled_at: Union[str, datetime, None] | Omit = omit,
        subject: Optional[str] | Omit = omit,
        template: Optional[TemplateRefParam] | Omit = omit,
        text: Optional[str] | Omit = omit,
        to: SequenceNotStr[str] | Omit = omit,
        idempotency_key: str | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageSendResponse:
        """Sends a template or plain text to one or more recipients.

        A `202` confirms
        acceptance. A missing SMS route can cause a later delivery failure. Supports
        multi-channel broadcast — when multiple channels are specified (e.g. ["sms",
        "whatsapp"]), a separate message is created for each distinct (recipient,
        channel) pair: a recipient or channel listed twice is sent once. To choose which
        of your own numbers a send goes out from, use 'channels': {"sms": [{"from":
        ["+12125550000", "+14155550000"]}]}. Each channel holds a list of entries, each
        with 'from' and optionally 'country' and 'strategy'; 'country' and 'strategy'
        are stored but not acted on yet, so every entry's numbers apply to every
        recipient on that channel. Every number listed must be an active sender on your
        account. Like the other account-level preconditions below, that is checked per
        message rather than when the request is received: the request is still accepted
        with 202, and each affected message is reported as BLOCKED with error code
        BUSINESS_029 on GET /v3/messages/{id} and the message.blocked webhook. Each
        channel's numbers restrict which numbers that channel may use; it does not
        choose channels — 'channel' does, and the two can be combined. With 'channel'
        left at auto-detect, a recipient best served by a channel you listed no numbers
        for still goes out on it. Where several of the listed numbers could serve a
        recipient, routing prefers the one whose area code matches theirs. Keys: sms,
        whatsapp, rcs, mms. Returns immediately with per-recipient message IDs for async
        tracking via webhooks or the GET /v3/messages/{id} endpoint. Use sandbox: true
        to simulate without template lookup, message storage, queueing, callbacks or
        charges. An omitted or false flag allows delivery. On a live send, an unknown
        template returns 404 (RESOURCE_002), and an explicitly requested channel without
        template approval can return 400 (BUSINESS_012). Later preconditions include
        insufficient balance, a template not approved for sending, or free-form content
        with no open conversation with the contact. These later gates can produce
        BLOCKED after 202 on GET /v3/messages/{id} and the message.blocked webhook. To
        send later, set scheduled_at (ISO-8601 with an explicit UTC offset; a value
        without one is rejected) between 1 minute and 30 days ahead: the response is a
        ScheduledSendMessageResponse (the same fields plus scheduled_at; status is still
        QUEUED). A message held as SCHEDULED becomes eligible for asynchronous release
        at that time, and a message.scheduled webhook fires once it is held. Balance and
        template approval are evaluated at release, not at acceptance. Quiet hours are
        not checked when the request is accepted: if the time falls inside a legally
        protected quiet-hours window for a recipient, that message is moved to the next
        allowed time at release and a second message.scheduled webhook reports the new
        scheduled_at. An account may hold at most 1,000,000 scheduled messages at once:
        a message scheduled past that is reported as BLOCKED (LIMIT_001) instead of
        being held. Pass an optional agent_id (UUID of one of your non-retired Sent
        Agents) to hand off each recipient to that agent once their message is accepted
        by the provider (SENT). For scheduled messages, enrollment runs after release
        when the message is sent; cancelled, blocked, or failed sends (including carrier
        failures received before enrollment runs) are not enrolled, and a carrier
        failure arriving after enrollment ends the newly created instance if no turn has
        started yet. The agent's configured mode governs routing and wakes, and the
        transactional send does not count against the agent's spend cap.

        Args:
          agent_id: Optional Sent Agent ID to hand this conversation off to. The agent must belong
              to your account and must not be stopped or archived. Each recipient is enrolled
              with the agent asynchronously once their message is accepted by the provider
              (SENT), including when a scheduled message is released, and the agent's
              configured mode governs routing and wakes. Cancelled, blocked, or failed sends
              (including carrier failures received before enrollment runs) are not enrolled,
              and a carrier failure arriving after enrollment ends the newly created instance
              if no turn has started yet. Transactional sends with agent_id do not count
              against the agent's spend cap or billing.

          channel: Channels to broadcast on, e.g. ["whatsapp", "sms"]. Each channel produces a
              separate message per recipient. A channel listed more than once is sent on once,
              so each recipient gets at most one message per distinct channel. "sent" =
              auto-detect. Defaults to ["sent"] (auto-detect) if omitted.

          channels: Which of your own numbers to send from, keyed by channel, each channel holding a
              list of entries: {"sms": [{"country": "US", "from": ["+12125550000",
              "+14155550000"]}, {"from": ["+447700800001"]}]}. Any real channel may be a key;
              sent, which is auto-detect rather than a channel, is rejected. country and
              strategy are accepted and stored but not acted on yet: every entry's numbers
              apply to every recipient on that channel.

              This does not choose channels — Channel does, and the two combine: "channel":
              ["sms"] with an sms list sends on SMS from those numbers. Each list only narrows
              which of its own channel's routes may win, so with Channel left at auto-detect a
              recipient best served by a channel with no list still goes out on it. Routing
              itself is unchanged: the same rules are scored and ranked the same way, with
              routes pinned to numbers you did not list removed from the running.

              Each channel's list is independent: an sms list does not restrict MMS. To choose
              the numbers a message may go out from as MMS, name them under mms. MMS sends
              from your SMS numbers, so an mms list may name any of your active SMS numbers
              whose market carries MMS — the ones listed under mms in your channels.

              Every number must be an active sender on your account. The request itself is
              still accepted (202) if one is not — like every other send-time rule, that is
              decided per message, so each affected message is recorded BLOCKED with error
              code BUSINESS_029 and reported on GET /v3/messages and the status webhook.

          media_urls: Attachments for this send, as publicly fetchable https URLs. Used by the MMS
              channel and ignored by every other one.

              Supplying these replaces the media on the template's mms body rather than adding
              to it, so a template can hold a default creative while a caller still sends
              something recipient-specific.

              Their presence is also what makes a message eligible for MMS on an auto-detect
              send: a message with nothing attached is delivered as SMS, because an MMS with
              no media is a more expensive text message. For the same reason a send that names
              mms in channel with nothing attached, here or on the template, is refused with
              a 400.

              The recipient's carrier fetches each URL after the send is accepted, so it must
              stay publicly reachable — a link that expires, or one behind auth, arrives as a
              failed message.

          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          scheduled_at: Optional future send time as an ISO-8601 timestamp with an explicit UTC offset,
              e.g. 2026-10-01T09:00:00+02:00 or 2026-10-01T07:00:00Z. A value without an
              offset is rejected (400) rather than read in the server's zone. The offset only
              fixes the instant: it is stored and echoed in UTC as scheduled_at. Omit to send
              now. Must be at least one minute ahead and at most 30 days ahead. The initial
              response is QUEUED. A held message becomes SCHEDULED and eligible for
              asynchronous release at that time. Quiet hours, balance and template approval
              are evaluated at release, not at acceptance: a message whose time falls inside a
              recipient's protected quiet-hours window is moved to the next allowed time and a
              second message.scheduled webhook reports the new scheduled_at.

          subject: Subject line for this send, overriding the template's. MMS only; ignored on
              every other channel. Most handsets render it above the body, some ignore it
              entirely.

          template: SDK-style template reference: resolve by id, by slug or by name (exactly one),
              with optional parameters.

          text: Plain-text (free-form) message body, at most 4,096 characters. Provide either
              Template or this.

          to: Recipient numbers that can be normalized to E.164. Responses can echo the input
              without a leading plus. A number listed more than once, in any format, is sent
              to once. The deployment's recipient limit applies (default 1,000 per request).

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
            "/v3/messages",
            body=maybe_transform(
                {
                    "agent_id": agent_id,
                    "channel": channel,
                    "channels": channels,
                    "media_urls": media_urls,
                    "sandbox": sandbox,
                    "scheduled_at": scheduled_at,
                    "subject": subject,
                    "template": template,
                    "text": text,
                    "to": to,
                },
                message_send_params.MessageSendParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageSendResponse,
        )


class AsyncMessagesResource(AsyncAPIResource):
    """Send a message and follow what happened to it.

    One endpoint sends on any channel: pass `channel: "sent"` and we pick between SMS, WhatsApp and RCS per recipient using your routing rules, or name a channel to pin it. A send is accepted asynchronously — `POST /v3/messages` returns an id, and delivery is reported through `GET /v3/messages/{id}`, its activities, or a webhook.

    **A message needs a sender.** What you can send, where, and at what cost is decided by the markets under **Channels**. A `202` can be followed by a routing failure if there is no sender for the destination. Check the individual message status.

    **A message can be resent.** `POST /v3/messages/{id}/resend` sends a finished message — typically one BLOCKED for insufficient balance — again, as a new message with its own id. It is a new send, not a free retry: every policy runs again, the new message is billed, and its status webhooks fire for its own id. A FILTERED message is never resendable.

    **A scheduled message can be called off.** `POST /v3/messages/{id}/cancel` cancels a send you scheduled with `scheduled_at`, as long as it has not been released yet. Cancelling is free, fires `message.cancelled`, and is final — a cancelled message cannot be resent.
    """

    @cached_property
    def with_raw_response(self) -> AsyncMessagesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sentdm/sent-dm-python#accessing-raw-response-data-eg-headers
        """
        return AsyncMessagesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncMessagesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sentdm/sent-dm-python#with_streaming_response
        """
        return AsyncMessagesResourceWithStreamingResponse(self)

    async def cancel(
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
    ) -> APIResponseOfCancelledMessage:
        """
        Calls off a message you scheduled with `scheduled_at`, before it is released for
        sending. The message moves to `CANCELLED`, which is terminal, and it is never
        sent.

        **Only a SCHEDULED message can be cancelled.** A message that has already been
        released — queued, in flight, or finished — returns 409. The release sweeper
        runs continuously, so a cancellation sent within about a minute of the scheduled
        instant can lose that race and be refused; cancel with time to spare.

        **One message per call.** A send to many recipients, or on several channels,
        becomes one message per recipient × channel, each with its own id; cancel the
        ones you want stopped. There is no bulk cancellation.

        **Cancelling is free**, and nothing was charged for the hold in the first place
        — a scheduled message is only priced and billed at release.

        **The `message.cancelled` event** carries the original `scheduled_at`. Repeating
        the cancellation returns `200` without creating another event. Webhook delivery
        can retry. `Idempotency-Key` is honoured.

        A cancelled message cannot be resent — send a new one.

        The response is the message itself, in the same shape `GET /v3/messages/{id}`
        returns, so the `status` you read back is the one now stored on the row, and
        `scheduled_at` is the time it would have gone out. `GET /v3/messages/{id}` keeps
        reporting both afterwards.

        Sent writes CANCELLED before reading the timeline, so the returned `events`
        includes the cancellation. A separate cached message lookup can briefly show the
        previous state.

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
            path_template("/v3/messages/{id}/cancel", id=id),
            body=await async_maybe_transform({"sandbox": sandbox}, message_cancel_params.MessageCancelParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseOfCancelledMessage,
        )

    async def resend(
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
    ) -> MessageSendResponse:
        """
        Resends a message you already sent, as a new message, without rebuilding the
        request. The typical use is recovering a BLOCKED message — for example one
        refused for insufficient balance — after the account has been topped up.

        **A resend is a new message.** It gets its own message id, returned in
        `recipients[0].message_id`, with its own status, delivery attempts and charge.
        The message you resent is left exactly as it was. Each accepted resend is
        billed; a client that resends on every failure is charged on every loop.

        **Every policy runs again.** The resend goes back through the full send pipeline
        — consent, balance, KYC and channel quota, template approval, quiet hours and
        channel health — so it can land on BLOCKED, FILTERED or SCHEDULED again rather
        than being sent, exactly as a fresh send would. Status webhooks (message.queued,
        message.sent, message.delivered, message.blocked, message.filtered,
        message.failed) fire for the new message id.

        **What can be resent.** A message in a terminal state — DELIVERED, FAILED, READ
        or BLOCKED — or one stuck at SENT for more than 15 minutes. A FILTERED message
        can never be resent: the recipient opted out or a routing rule refused the send.
        A message still in flight (QUEUED, PROCESSED, ROUTED), held for quiet hours
        (SCHEDULED), or SENT less than 15 minutes ago returns 409. A message can be
        resent more than once, one resend at a time: while an earlier resend of it is
        still in flight, a new resend returns 409. Each accepted resend is another new
        message. A resend can itself be resent; the new message's parent is still the
        original.

        The resend keeps the channel the message was originally requested on; the
        channel cannot be changed on a resend. To change channels, send a new message.
        An identical retry with the same `Idempotency-Key` can replay a stored success.
        Check the outcome before retrying to avoid duplicate sends.

        The response has the same shape as `POST /v3/messages`: `recipients` has a
        single entry whose `message_id` is the new message's id.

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
            path_template("/v3/messages/{id}/resend", id=id),
            body=await async_maybe_transform({"sandbox": sandbox}, message_resend_params.MessageResendParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageSendResponse,
        )

    async def retrieve_activities(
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
    ) -> APIResponseOfMessageActivities:
        """Retrieves the activity log for a specific message.

        Activities track the message
        lifecycle including acceptance, processing, sending, delivery, and any errors.
        Only the newest entry per status is returned, including SCHEDULED, CANCELLED,
        FILTERED and BLOCKED. SCHEDULED and CANCELLED can carry scheduled_at, the latest
        hold's due time. Prices are message totals repeated on each activity.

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
            path_template("/v3/messages/{id}/activities", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseOfMessageActivities,
        )

    async def retrieve_status(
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
    ) -> APIResponseOfMessage:
        """Retrieves the current status and details of a message by ID.

        Includes delivery
        status, timestamps, and error information if applicable. A message that is or
        was held for a later time (a send you scheduled with scheduled_at, a quiet-hours
        hold, or a message you cancelled while it was held) is returned as a
        ScheduledMessageResponse: the same fields plus scheduled_at, the instant it is
        held for in UTC — or, on a CANCELLED message, the instant that was called off. A
        message sent immediately has no scheduled_at key.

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
            path_template("/v3/messages/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseOfMessage,
        )

    async def send(
        self,
        *,
        agent_id: Optional[str] | Omit = omit,
        channel: Optional[SequenceNotStr[str]] | Omit = omit,
        channels: Optional[Dict[str, Iterable[MessageChannelOptionsParam]]] | Omit = omit,
        media_urls: Optional[SequenceNotStr[str]] | Omit = omit,
        sandbox: bool | Omit = omit,
        scheduled_at: Union[str, datetime, None] | Omit = omit,
        subject: Optional[str] | Omit = omit,
        template: Optional[TemplateRefParam] | Omit = omit,
        text: Optional[str] | Omit = omit,
        to: SequenceNotStr[str] | Omit = omit,
        idempotency_key: str | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> MessageSendResponse:
        """Sends a template or plain text to one or more recipients.

        A `202` confirms
        acceptance. A missing SMS route can cause a later delivery failure. Supports
        multi-channel broadcast — when multiple channels are specified (e.g. ["sms",
        "whatsapp"]), a separate message is created for each distinct (recipient,
        channel) pair: a recipient or channel listed twice is sent once. To choose which
        of your own numbers a send goes out from, use 'channels': {"sms": [{"from":
        ["+12125550000", "+14155550000"]}]}. Each channel holds a list of entries, each
        with 'from' and optionally 'country' and 'strategy'; 'country' and 'strategy'
        are stored but not acted on yet, so every entry's numbers apply to every
        recipient on that channel. Every number listed must be an active sender on your
        account. Like the other account-level preconditions below, that is checked per
        message rather than when the request is received: the request is still accepted
        with 202, and each affected message is reported as BLOCKED with error code
        BUSINESS_029 on GET /v3/messages/{id} and the message.blocked webhook. Each
        channel's numbers restrict which numbers that channel may use; it does not
        choose channels — 'channel' does, and the two can be combined. With 'channel'
        left at auto-detect, a recipient best served by a channel you listed no numbers
        for still goes out on it. Where several of the listed numbers could serve a
        recipient, routing prefers the one whose area code matches theirs. Keys: sms,
        whatsapp, rcs, mms. Returns immediately with per-recipient message IDs for async
        tracking via webhooks or the GET /v3/messages/{id} endpoint. Use sandbox: true
        to simulate without template lookup, message storage, queueing, callbacks or
        charges. An omitted or false flag allows delivery. On a live send, an unknown
        template returns 404 (RESOURCE_002), and an explicitly requested channel without
        template approval can return 400 (BUSINESS_012). Later preconditions include
        insufficient balance, a template not approved for sending, or free-form content
        with no open conversation with the contact. These later gates can produce
        BLOCKED after 202 on GET /v3/messages/{id} and the message.blocked webhook. To
        send later, set scheduled_at (ISO-8601 with an explicit UTC offset; a value
        without one is rejected) between 1 minute and 30 days ahead: the response is a
        ScheduledSendMessageResponse (the same fields plus scheduled_at; status is still
        QUEUED). A message held as SCHEDULED becomes eligible for asynchronous release
        at that time, and a message.scheduled webhook fires once it is held. Balance and
        template approval are evaluated at release, not at acceptance. Quiet hours are
        not checked when the request is accepted: if the time falls inside a legally
        protected quiet-hours window for a recipient, that message is moved to the next
        allowed time at release and a second message.scheduled webhook reports the new
        scheduled_at. An account may hold at most 1,000,000 scheduled messages at once:
        a message scheduled past that is reported as BLOCKED (LIMIT_001) instead of
        being held. Pass an optional agent_id (UUID of one of your non-retired Sent
        Agents) to hand off each recipient to that agent once their message is accepted
        by the provider (SENT). For scheduled messages, enrollment runs after release
        when the message is sent; cancelled, blocked, or failed sends (including carrier
        failures received before enrollment runs) are not enrolled, and a carrier
        failure arriving after enrollment ends the newly created instance if no turn has
        started yet. The agent's configured mode governs routing and wakes, and the
        transactional send does not count against the agent's spend cap.

        Args:
          agent_id: Optional Sent Agent ID to hand this conversation off to. The agent must belong
              to your account and must not be stopped or archived. Each recipient is enrolled
              with the agent asynchronously once their message is accepted by the provider
              (SENT), including when a scheduled message is released, and the agent's
              configured mode governs routing and wakes. Cancelled, blocked, or failed sends
              (including carrier failures received before enrollment runs) are not enrolled,
              and a carrier failure arriving after enrollment ends the newly created instance
              if no turn has started yet. Transactional sends with agent_id do not count
              against the agent's spend cap or billing.

          channel: Channels to broadcast on, e.g. ["whatsapp", "sms"]. Each channel produces a
              separate message per recipient. A channel listed more than once is sent on once,
              so each recipient gets at most one message per distinct channel. "sent" =
              auto-detect. Defaults to ["sent"] (auto-detect) if omitted.

          channels: Which of your own numbers to send from, keyed by channel, each channel holding a
              list of entries: {"sms": [{"country": "US", "from": ["+12125550000",
              "+14155550000"]}, {"from": ["+447700800001"]}]}. Any real channel may be a key;
              sent, which is auto-detect rather than a channel, is rejected. country and
              strategy are accepted and stored but not acted on yet: every entry's numbers
              apply to every recipient on that channel.

              This does not choose channels — Channel does, and the two combine: "channel":
              ["sms"] with an sms list sends on SMS from those numbers. Each list only narrows
              which of its own channel's routes may win, so with Channel left at auto-detect a
              recipient best served by a channel with no list still goes out on it. Routing
              itself is unchanged: the same rules are scored and ranked the same way, with
              routes pinned to numbers you did not list removed from the running.

              Each channel's list is independent: an sms list does not restrict MMS. To choose
              the numbers a message may go out from as MMS, name them under mms. MMS sends
              from your SMS numbers, so an mms list may name any of your active SMS numbers
              whose market carries MMS — the ones listed under mms in your channels.

              Every number must be an active sender on your account. The request itself is
              still accepted (202) if one is not — like every other send-time rule, that is
              decided per message, so each affected message is recorded BLOCKED with error
              code BUSINESS_029 and reported on GET /v3/messages and the status webhook.

          media_urls: Attachments for this send, as publicly fetchable https URLs. Used by the MMS
              channel and ignored by every other one.

              Supplying these replaces the media on the template's mms body rather than adding
              to it, so a template can hold a default creative while a caller still sends
              something recipient-specific.

              Their presence is also what makes a message eligible for MMS on an auto-detect
              send: a message with nothing attached is delivered as SMS, because an MMS with
              no media is a more expensive text message. For the same reason a send that names
              mms in channel with nothing attached, here or on the template, is refused with
              a 400.

              The recipient's carrier fetches each URL after the send is accepted, so it must
              stay publicly reachable — a link that expires, or one behind auth, arrives as a
              failed message.

          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          scheduled_at: Optional future send time as an ISO-8601 timestamp with an explicit UTC offset,
              e.g. 2026-10-01T09:00:00+02:00 or 2026-10-01T07:00:00Z. A value without an
              offset is rejected (400) rather than read in the server's zone. The offset only
              fixes the instant: it is stored and echoed in UTC as scheduled_at. Omit to send
              now. Must be at least one minute ahead and at most 30 days ahead. The initial
              response is QUEUED. A held message becomes SCHEDULED and eligible for
              asynchronous release at that time. Quiet hours, balance and template approval
              are evaluated at release, not at acceptance: a message whose time falls inside a
              recipient's protected quiet-hours window is moved to the next allowed time and a
              second message.scheduled webhook reports the new scheduled_at.

          subject: Subject line for this send, overriding the template's. MMS only; ignored on
              every other channel. Most handsets render it above the body, some ignore it
              entirely.

          template: SDK-style template reference: resolve by id, by slug or by name (exactly one),
              with optional parameters.

          text: Plain-text (free-form) message body, at most 4,096 characters. Provide either
              Template or this.

          to: Recipient numbers that can be normalized to E.164. Responses can echo the input
              without a leading plus. A number listed more than once, in any format, is sent
              to once. The deployment's recipient limit applies (default 1,000 per request).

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
            "/v3/messages",
            body=await async_maybe_transform(
                {
                    "agent_id": agent_id,
                    "channel": channel,
                    "channels": channels,
                    "media_urls": media_urls,
                    "sandbox": sandbox,
                    "scheduled_at": scheduled_at,
                    "subject": subject,
                    "template": template,
                    "text": text,
                    "to": to,
                },
                message_send_params.MessageSendParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=MessageSendResponse,
        )


class MessagesResourceWithRawResponse:
    def __init__(self, messages: MessagesResource) -> None:
        self._messages = messages

        self.cancel = to_raw_response_wrapper(
            messages.cancel,
        )
        self.resend = to_raw_response_wrapper(
            messages.resend,
        )
        self.retrieve_activities = to_raw_response_wrapper(
            messages.retrieve_activities,
        )
        self.retrieve_status = to_raw_response_wrapper(
            messages.retrieve_status,
        )
        self.send = to_raw_response_wrapper(
            messages.send,
        )


class AsyncMessagesResourceWithRawResponse:
    def __init__(self, messages: AsyncMessagesResource) -> None:
        self._messages = messages

        self.cancel = async_to_raw_response_wrapper(
            messages.cancel,
        )
        self.resend = async_to_raw_response_wrapper(
            messages.resend,
        )
        self.retrieve_activities = async_to_raw_response_wrapper(
            messages.retrieve_activities,
        )
        self.retrieve_status = async_to_raw_response_wrapper(
            messages.retrieve_status,
        )
        self.send = async_to_raw_response_wrapper(
            messages.send,
        )


class MessagesResourceWithStreamingResponse:
    def __init__(self, messages: MessagesResource) -> None:
        self._messages = messages

        self.cancel = to_streamed_response_wrapper(
            messages.cancel,
        )
        self.resend = to_streamed_response_wrapper(
            messages.resend,
        )
        self.retrieve_activities = to_streamed_response_wrapper(
            messages.retrieve_activities,
        )
        self.retrieve_status = to_streamed_response_wrapper(
            messages.retrieve_status,
        )
        self.send = to_streamed_response_wrapper(
            messages.send,
        )


class AsyncMessagesResourceWithStreamingResponse:
    def __init__(self, messages: AsyncMessagesResource) -> None:
        self._messages = messages

        self.cancel = async_to_streamed_response_wrapper(
            messages.cancel,
        )
        self.resend = async_to_streamed_response_wrapper(
            messages.resend,
        )
        self.retrieve_activities = async_to_streamed_response_wrapper(
            messages.retrieve_activities,
        )
        self.retrieve_status = async_to_streamed_response_wrapper(
            messages.retrieve_status,
        )
        self.send = async_to_streamed_response_wrapper(
            messages.send,
        )
