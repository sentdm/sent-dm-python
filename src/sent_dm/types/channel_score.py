# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["ChannelScore"]


class ChannelScore(BaseModel):
    channel: Optional[str] = None

    fail_score: Optional[int] = None
    """Percentage ending in FAILED.

    Excludes FILTERED, BLOCKED, SCHEDULED and CANCELLED from the denominator.
    """

    success_score: Optional[int] = None
    """Percentage reaching SENT/DELIVERED/READ outbound or RECEIVED inbound.

    Excludes FILTERED, BLOCKED, SCHEDULED and CANCELLED from the denominator.
    """
