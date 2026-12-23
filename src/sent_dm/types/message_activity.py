# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

from typing import Optional

from pydantic import Field as FieldInfo

from datetime import datetime

__all__ = ["MessageActivity"]

class MessageActivity(BaseModel):
    """
    A single message activity event for v3 API.

    SCHEDULED and CANCELLED can carry scheduled_at.
    """
    active_contact_price: Optional[str] = None
    """
    Total active contact markup for the message, repeated on each activity to four
    decimal places.
    """

    description: Optional[str] = None
    """Human-readable description of the activity"""

    from_: Optional[str] = FieldInfo(alias = "from", default = None)
    """
    Sender phone number for this activity (the customer's sending number for
    outbound, the external sender for inbound). Null when not reported by the
    provider.
    """

    price: Optional[str] = None
    """
    Total channel cost for the message, repeated on each activity to four decimal
    places.
    """

    reason: Optional[str] = None
    """
    A human-readable sentence for reason_code, for example "The recipient is not
    registered on this channel" Omitted whenever reason_code is.
    """

    reason_code: Optional[str] = None
    """
    Why the message reached this status, as a stable platform code such as
    DELIVERY_007 or BUSINESS_003. Present on FAILED, FILTERED and BLOCKED
    activities; omitted on every status that needs no explanation. Switch on this
    rather than on reason: the code is stable, the wording may be improved. Same
    wire name and vocabulary as on the message and the webhook.
    """

    scheduled_at: Optional[datetime] = None
    """Due time in UTC on SCHEDULED or the time called off on CANCELLED.

    If quiet hours move the hold, the timeline returns only the later SCHEDULED
    entry.
    """

    status: Optional[str] = None
    """Activity status.

    Outbound: QUEUED, PROCESSED, ROUTED, SCHEDULED, SENT, DELIVERED, READ, FAILED,
    CANCELLED, FILTERED, BLOCKED. Inbound (from contact): RECEIVED (terminal).
    """

    timestamp: Optional[datetime] = None
    """When this activity occurred"""