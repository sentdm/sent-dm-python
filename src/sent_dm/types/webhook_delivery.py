# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional

from .message_event import MessageEvent

from .inbound_message_event import InboundMessageEvent

from .template_event import TemplateEvent

from .channel_event import ChannelEvent

from .contact_event import ContactEvent

from .link_event import LinkEvent

from .call_event import CallEvent

from .agent_event import AgentEvent

from typing_extensions import TypeAliasType, TypeAlias

from .._models import BaseModel

from datetime import datetime

__all__ = ["WebhookDelivery", "EventData"]

EventData: TypeAlias = Union[MessageEvent, InboundMessageEvent, TemplateEvent, ChannelEvent, ContactEvent, LinkEvent, CallEvent, AgentEvent, Optional[object], None]

class WebhookDelivery(BaseModel):
    id: Optional[str] = None

    created_at: Optional[datetime] = None

    delivery_attempts: Optional[int] = None

    delivery_status: Optional[str] = None

    error_message: Optional[str] = None

    event_data: Optional[EventData] = None
    """The original event body, or null when the delivery provider no longer has it.

    One of the eight webhook envelopes:

    message — an outbound message changed status. message with event:
    message.received — someone replied to you. templates — a template was approved,
    rejected, paused or similar. channel — one of your markets moved in provisioning
    or compliance. contact — a consent signal: opt-in, opt-out or help. link — a
    tracked short link was clicked or a hosted file downloaded, or one expired or
    was revoked. call — a phone call changed state or a recording became available.
    agent — a Sent agent changed status, performed an activity, or awaits a
    decision.

    Read field and event to tell which, the same way your endpoint does. The two
    message envelopes are the reason that is two fields and not one: they share a
    field and differ by event.

    Treat the list as open. New families are added over time, and a handler that
    rejects an envelope it does not recognise will break on the next addition rather
    than ignore it.
    """

    event_type: Optional[str] = None

    http_status_code: Optional[int] = None

    processing_completed_at: Optional[datetime] = None

    processing_started_at: Optional[datetime] = None

    response_body: Optional[str] = None