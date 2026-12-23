# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional

from .inbound_message_event_payload import InboundMessageEventPayload

from typing_extensions import TypeAliasType, TypeAlias

from .._models import BaseModel

__all__ = ["InboundMessageEvent", "Payload"]

Payload: TypeAlias = Union[InboundMessageEventPayload, Optional[object], None]

class InboundMessageEvent(BaseModel):
    """The envelope Sent POSTs to a subscribed webhook endpoint.

    Every event shares this shape and
    varies only in Payload.
    """
    event: Optional[str] = None
    """
    The specific event within the family, for example message.delivered,
    message.received or contact.opt_out. Absent on events that have no subtype, so
    treat it as optional.
    """

    field: Optional[str] = None
    """The event family, for example message, templates or contact.

    Route on this first, then on event for the specific change.
    """

    payload: Optional[Payload] = None
    """The event-specific body."""

    request_id: Optional[str] = None
    """
    Groups every delivery that came from one action, so a subscriber can batch
    without the feed having to send an aggregate event that averages several states.
    Omitted on families that do not set it.
    """

    timestamp: Optional[str] = None
    """When Sent emitted the event, in UTC (yyyy-MM-ddTHH:mm:ssZ).

    This is the emission time, not the time the underlying change happened. Use the
    timestamp inside the payload for the latter.
    """