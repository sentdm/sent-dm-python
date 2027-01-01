# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["MessageRecipient"]


class MessageRecipient(BaseModel):
    """What one recipient of a send got, as the API reports it."""

    body: Optional[str] = None
    """Body preview when available.

    Automatic routing can show an SMS preview before the final channel is selected.
    A preview longer than 4,096 characters is cut there. Simulated recipients can
    omit it.
    """

    channel: Optional[str] = None
    """Requested channel: sms, whatsapp, rcs or mms.

    Automatic routing returns sent on live requests and can be null in sandbox.
    """

    message_id: Optional[str] = None
    """Identifier for tracking this recipient's message."""

    to: Optional[str] = None
    """Recipient as supplied, which can omit the leading plus."""
