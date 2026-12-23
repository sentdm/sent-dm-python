# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional, Dict, List

from .._types import SequenceNotStr

from typing_extensions import Literal, TypedDict

__all__ = ["WebhookSenderProfileConfigParam"]

class WebhookSenderProfileConfigParam(TypedDict, total=False):
    """
    Request-only, accepted and ignored: the selection sender profile copies of a webhook once received.
    """
    event_filters: Optional[Dict[str, SequenceNotStr[str]]]
    """Keys must be recognized customer event parents. Values are subtype lists."""

    event_types: List[Literal["agent", "call", "channel", "contact", "link", "message", "templates"]]