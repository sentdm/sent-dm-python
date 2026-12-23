# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict, Literal, Annotated, TypeAliasType, TypeAlias

from typing import Optional, Union

from .channels.market_compliance_param import MarketComplianceParam

from .._utils import PropertyInfo

from .sender_profile_billing_request_param import SenderProfileBillingRequestParam

from .sender_profile_channels_param import SenderProfileChannelsParam

__all__ = ["SenderProfileCreateParams", "Billing", "Channels"]

class SenderProfileCreateParams(TypedDict, total=False):
    agent_template_id: Optional[str]
    """
    One of the organization's agent templates (GET /v3/agents/templates with the
    organization's key) to make an agent from on the new profile as soon as it
    exists. The agent is a draft with the template's definition; give it the
    profile's numbers and activate it through /v3/agents with the profile's
    x-profile-id. Agents must be enabled for the organization. A sender profile's
    own template cannot be used: it is that profile's alone.
    """

    billing: Optional[Billing]
    """
    Who pays for what this profile sends. { "inherit": true } bills the
    organization; { "inherit": false } (or an empty block) bills the profile only.
    Omitting the block bills the profile first, with the organization covering what
    the profile's balance cannot. Reads report that default as { "inherit": false };
    GET /v3/me reports it in settings.billing_model.
    """

    channels: Optional[Channels]
    """The channels the profile sends on.

    Each is independently the profile's own or absent — none can be inherited, so
    none carries a mode and presence is the whole of the request.

    A profile can send SMS in several markets, but create takes one — the market it
    starts in. Further markets are added through POST /v3/channels/sms with
    x-profile-id, and a read returns them all as a list. Create stays singular
    permanently rather than being a list that accepts one entry: the constraint is
    in the type, and there is no later widening to break the contract.
    """

    compliance: MarketComplianceParam
    """The compliance values a market registers with.

    `brand` and `campaign` apply to US `TEN_DLC`; other markets use keys from their
    own requirements for answers. Upload files separately.
    """

    description: Optional[str]

    name: str
    """Display name for the profile. Required."""

    notifications: Optional[Literal["ORGANIZATION", "SENDER_PROFILE", "ORGANIZATION_AND_SENDER_PROFILE"]]
    """
    Who is notified about this profile's events: ORGANIZATION, SENDER_PROFILE, or
    ORGANIZATION_AND_SENDER_PROFILE. Omitting it leaves the profile on the
    Organization default.
    """

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    short_name: str
    """Short name, which is also the SMS sender id — required.

    3–11 characters of letters, numbers and spaces, with at least one letter.
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

Billing: TypeAlias = Union[SenderProfileBillingRequestParam, Optional[object]]

Channels: TypeAlias = Union[SenderProfileChannelsParam, Optional[object]]