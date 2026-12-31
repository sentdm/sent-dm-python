# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from .._models import BaseModel

__all__ = ["TemplateChannelStatus"]


class TemplateChannelStatus(BaseModel):
    """Where a template stands on one channel."""

    channel: Optional[str] = None
    """The channel: sms, whatsapp, rcs or mms"""

    reason: Optional[str] = None
    """Why the channel is not approved, when a reason was given"""

    reviewer: Optional[str] = None
    """
    Who a channel in review is waiting on: meta once it was submitted to Meta, or
    sent for Sent's own review. Null for a channel not in review, and for WhatsApp
    while it was not submitted to Meta
    """

    status: Optional[str] = None
    """APPROVED while the channel sends the template.

    Otherwise where its review stands: PENDING while it is in review, REJECTED once
    it was rejected, REVOKED when an approval was withdrawn, or the state WhatsApp
    reports for the template (PAUSED, DISABLED, DELETED and the like).
    """

    updated_at: Optional[datetime] = None
    """When the channel's status was last decided"""
