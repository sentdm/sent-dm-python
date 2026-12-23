# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict, Annotated

from typing import Optional

from .._utils import PropertyInfo

__all__ = ["WebhookListParams"]

class WebhookListParams(TypedDict, total=False):
    agent_id: Optional[str]
    """Only the webhooks of this Sent agent."""

    is_active: Optional[bool]

    page: int

    page_size: int

    search: Optional[str]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]