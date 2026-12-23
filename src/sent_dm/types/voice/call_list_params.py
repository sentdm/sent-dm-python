# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict, Literal, Annotated

from typing import Optional, Union

from datetime import datetime

from ..._utils import PropertyInfo

__all__ = ["CallListParams"]

class CallListParams(TypedDict, total=False):
    agent_id: Optional[str]
    """
    Optional filter on the voice agent that answered the call, such as
    agent_9f2ab000-0000-4000-8000-000000000001
    """

    direction: Literal["outbound", "inbound"]
    """
    Optional direction filter: outbound for calls placed from your app, inbound for
    calls to one of your numbers
    """

    from_: Annotated[Union[str, datetime, None], PropertyInfo(alias="from", format = "iso8601")]
    """Only calls started at or after this time (ISO 8601)"""

    mode: Literal["inapp", "agent"]
    """
    Optional mode filter: inapp for calls routed by your number's callback URL,
    agent for calls one of your voice agents answered
    """

    number: Optional[str]
    """
    Optional filter on the number that owns the call, one of your voice-enabled
    numbers in E.164 format
    """

    page: int
    """Page number (1-indexed)"""

    page_size: int
    """Number of items per page"""

    status: Literal["INITIATED", "RINGING", "ANSWERED", "COMPLETED", "FAILED", "NO_ANSWER", "REJECTED"]
    """
    Optional status filter: initiated, ringing, answered, completed, failed,
    no_answer or rejected
    """

    to: Annotated[Union[str, datetime, None], PropertyInfo(format = "iso8601")]
    """Only calls started at or before this time (ISO 8601)"""

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]