# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Optional
from typing_extensions import Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo
from .webhook_sender_profile_config_param import WebhookSenderProfileConfigParam

__all__ = ["WebhookUpdateParams"]


class WebhookUpdateParams(TypedDict, total=False):
    display_name: str

    endpoint_url: str
    """Supply an absolute HTTP or HTTPS URL."""

    event_filters: Optional[Dict[str, SequenceNotStr[str]]]
    """Keys must be recognized customer event parents. Values are subtype lists."""

    event_types: SequenceNotStr[str]

    is_inheritable: Optional[bool]
    """
    Makes this webhook inheritable by the organization's sender profiles (see
    create), or stops it being inheritable. Omit or pass null to keep it as it is.
    Only a version 2 webhook can be inheritable, and never an agent's.
    """

    retry_count: int

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    sender_profile: Optional[WebhookSenderProfileConfigParam]
    """
    Request-only, accepted and ignored: the selection sender profile copies of a
    webhook once received.
    """

    timeout_seconds: int

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]
