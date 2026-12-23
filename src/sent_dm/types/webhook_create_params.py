# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict, Literal, Annotated, TypeAliasType, TypeAlias

from typing import Optional, Dict, List, Union

from .._types import SequenceNotStr

from .._utils import PropertyInfo

from .webhook_sender_profile_config_param import WebhookSenderProfileConfigParam

__all__ = ["WebhookCreateParams", "SenderProfile"]

class WebhookCreateParams(TypedDict, total=False):
    agent_id: Optional[str]
    """
    One of your Sent agents: the webhook then receives only that agent's events, its
    agent events and the messages it sent or received, and is never inheritable:
    is_inheritable set with it is refused. Only the account the agent runs on can
    set it, and only on a version 2 webhook.
    """

    display_name: str

    endpoint_url: str

    event_filters: Optional[Dict[str, SequenceNotStr[str]]]
    """Keys must be recognized customer event parents. Values are subtype lists."""

    event_types: List[Literal["agent", "call", "channel", "contact", "link", "message", "templates"]]

    is_inheritable: bool
    """
    Also delivers every sender profile's events to this webhook, at the same URL and
    with the same signing secret, and lets each profile see the webhook and read the
    events about itself. Off by default: the organization's own events only. Only an
    organization's version 2 webhook can set it.
    """

    retry_count: int
    """Accepted and ignored: a webhook is retried on a fixed schedule."""

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    sender_profile: Optional[SenderProfile]
    """Legacy selection.

    Event types and filters are validated. Use is_inheritable to include sender
    profiles.
    """

    timeout_seconds: int
    """Accepted and ignored: the delivery timeout is fixed."""

    webhook_version: Optional[int]
    """Deprecated and ignored: every webhook is version 2."""

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]

SenderProfile: TypeAlias = Union[WebhookSenderProfileConfigParam, Optional[object]]