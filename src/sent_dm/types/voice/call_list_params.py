# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Optional
from datetime import datetime
from typing_extensions import Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["CallListParams"]


class CallListParams(TypedDict, total=False):
    agent_id: Optional[str]
    """
    Optional filter on the voice agent that answered the call, such as
    agent_9f2ab000-0000-4000-8000-000000000001
    """

    direction: Optional[str]
    """Filter by direction: outbound, inbound. Trimmed and matched ignoring case."""

    from_: Annotated[Union[str, datetime, None], PropertyInfo(alias="from", format="iso8601")]
    """Only calls started at or after this time (ISO 8601)"""

    mode: Optional[str]
    """Filter by mode: inapp, agent. Trimmed and matched ignoring case."""

    number: Optional[str]
    """
    Optional filter on the number that owns the call, one of your voice-enabled
    numbers in E.164 format
    """

    page: int
    """Page number (1-indexed)"""

    page_size: int
    """Number of items per page"""

    status: Optional[str]
    """
    Filter by status: INITIATED, RINGING, ANSWERED, COMPLETED, FAILED, NO_ANSWER,
    REJECTED. Trimmed and matched ignoring case.
    """

    to: Annotated[Union[str, datetime, None], PropertyInfo(format="iso8601")]
    """Only calls started at or before this time (ISO 8601)"""

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]
