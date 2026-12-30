# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from datetime import datetime
from typing_extensions import Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo
from .template_ref_param import TemplateRefParam
from .message_channel_options_param import MessageChannelOptionsParam

__all__ = ["MessageSendParams"]


class MessageSendParams(TypedDict, total=False):
    agent_id: Optional[str]
    """Optional Sent Agent ID to hand this conversation off to.

    The agent must belong to your account and must not be stopped or archived. Each
    recipient is enrolled with the agent asynchronously once their message is
    accepted by the provider (SENT), including when a scheduled message is released,
    and the agent's configured mode governs routing and wakes. Cancelled, blocked,
    or failed sends (including carrier failures received before enrollment runs) are
    not enrolled, and a carrier failure arriving after enrollment ends the newly
    created instance if no turn has started yet. Transactional sends with agent_id
    do not count against the agent's spend cap or billing.
    """

    channel: Optional[SequenceNotStr[str]]
    """Channels to broadcast on, e.g.

    ["whatsapp", "sms"]. Each channel produces a separate message per recipient. A
    channel listed more than once is sent on once, so each recipient gets at most
    one message per distinct channel. "sent" = auto-detect. Defaults to ["sent"]
    (auto-detect) if omitted.
    """

    channels: Optional[Dict[str, Iterable[MessageChannelOptionsParam]]]
    """
    Which of your own numbers to send from, keyed by channel, each channel holding a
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
    """

    media_urls: Optional[SequenceNotStr[str]]
    """Attachments for this send, as publicly fetchable https URLs.

    Used by the MMS channel and ignored by every other one.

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
    """

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    scheduled_at: Annotated[Union[str, datetime, None], PropertyInfo(format="iso8601")]
    """
    Optional future send time as an ISO-8601 timestamp with an explicit UTC offset,
    e.g. 2026-10-01T09:00:00+02:00 or 2026-10-01T07:00:00Z. A value without an
    offset is rejected (400) rather than read in the server's zone. The offset only
    fixes the instant: it is stored and echoed in UTC as scheduled_at. Omit to send
    now. Must be at least one minute ahead and at most 30 days ahead. The initial
    response is QUEUED. A held message becomes SCHEDULED and eligible for
    asynchronous release at that time. Quiet hours, balance and template approval
    are evaluated at release, not at acceptance: a message whose time falls inside a
    recipient's protected quiet-hours window is moved to the next allowed time and a
    second message.scheduled webhook reports the new scheduled_at.
    """

    subject: Optional[str]
    """Subject line for this send, overriding the template's.

    MMS only; ignored on every other channel. Most handsets render it above the
    body, some ignore it entirely.
    """

    template: Optional[TemplateRefParam]
    """
    SDK-style template reference: resolve by id, by slug or by name (exactly one),
    with optional parameters.
    """

    text: Optional[str]
    """Plain-text (free-form) message body, at most 4,096 characters.

    Provide either Template or this.
    """

    to: SequenceNotStr[str]
    """Recipient numbers that can be normalized to E.164.

    Responses can echo the input without a leading plus. A number listed more than
    once, in any format, is sent to once. The deployment's recipient limit applies
    (default 1,000 per request).
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]
