# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict, Literal, Annotated, TypeAliasType, TypeAlias

from typing import Optional, Dict, List, Union

from .._types import SequenceNotStr

from .._utils import PropertyInfo

from .webhook_sender_profile_config_param import WebhookSenderProfileConfigParam

__all__ = ["WebhookUpdateParams", "SenderProfile"]

class WebhookUpdateParams(TypedDict, total=False):
    display_name: str

    endpoint_url: str

    event_filters: Optional[Dict[str, SequenceNotStr[str]]]
    """Keys must be recognized customer event parents. Values are subtype lists."""

    event_types: List[Literal["agent", "call", "channel", "contact", "link", "message", "templates"]]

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

    sender_profile: Optional[SenderProfile]
    """Accepted and ignored.

    A version 1 webhook keeps the sender profile selection and the copies it already
    has, and other changes to it are still copied onto them. To reach sender
    profiles, set is_inheritable.
    """

    timeout_seconds: int

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]

SenderProfile: TypeAlias = Union[WebhookSenderProfileConfigParam, Optional[object]]