# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from .._models import BaseModel

__all__ = ["TemplateVersionChannel"]


class TemplateVersionChannel(BaseModel):
    """The review of one version of a template on one channel."""

    channel: Optional[str] = None
    """The channel: sms, whatsapp, rcs or mms"""

    live: Optional[bool] = None
    """
    Whether this is the version the channel sends, when it sends: approved there and
    not stopped by Meta. Whether the account can send on the channel (an active
    sender) is not part of it
    """

    reason: Optional[str] = None
    """Why the channel is not approved, when a reason was given"""

    reviewer: Optional[str] = None
    """
    Who a channel in review is waiting on: meta once it was submitted to Meta, or
    sent for Sent's own review. Null for a channel not in review, and for WhatsApp
    while it was not submitted to Meta
    """

    status: Optional[str] = None
    """
    PENDING, APPROVED, REJECTED, REVOKED when an approval was withdrawn, SUPERSEDED
    when a newer version replaced it before a decision, or the state WhatsApp
    reports for the template (PAUSED, DISABLED, DELETED and the like)
    """

    updated_at: Optional[datetime] = None
    """When the channel was decided, or submitted while it is in review"""
