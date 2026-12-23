# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional

from .sender_profile_billing import SenderProfileBilling

from typing_extensions import TypeAliasType, TypeAlias

from .channels_state import ChannelsState

from .channels.supplied_compliance import SuppliedCompliance

from .._models import BaseModel

from datetime import datetime

__all__ = ["SenderProfile", "Billing", "Channels", "Compliance"]

Billing: TypeAlias = Union[SenderProfileBilling, Optional[object], None]

Channels: TypeAlias = Union[ChannelsState, Optional[object], None]

Compliance: TypeAlias = Union[SuppliedCompliance, Optional[object], None]

class SenderProfile(BaseModel):
    """
    A sender profile as the API reports it — the same document the create call accepts, plus the read-only
    facts it cannot: each market's status and what it still owes.

    No status at the profile, brand or campaign level. Brand and campaign are identity, and
    identity has no lifecycle. What has one is the registration of a sender in a market, and the approval of
    a channel — so status lives there, where it says which specific thing is blocked rather than flattening
    several answers into one.
    """
    id: Optional[str] = None

    agent_error: Optional[str] = None
    """
    Why no agent was made from agent_template_id, when the profile was created and
    the agent could not be: the profile stands, and the agent can be made with POST
    /v3/agents and template_id.
    """

    agent_id: Optional[str] = None
    """The draft agent made from agent_template_id when the profile was created.

    Only on that answer, and left out when none was asked for.
    """

    api_key: Optional[str] = None
    """The API key for this profile.

    Returned by create and by nothing else. It is shown once; a read that repeated
    it would turn every profile list into a credential dump and put the key into any
    log or cache that keeps a response body.

    Omitted rather than null on a read. A key field that is always present and
    always empty suggests it could be populated, which is an invitation to populate
    it; absent says there is nothing to look for. Doing it with a serializer
    condition rather than a second response type keeps create and read on one shape,
    which is what stops them drifting.
    """

    billing: Optional[Billing] = None
    """inherit: true for organization billing.

    False for both profile-only billing and profile billing with organization
    fallback.
    """

    channels: Optional[Channels] = None
    """The channels a profile sends on.

    SMS is a list because a profile can send in several markets; WhatsApp and RCS
    are single, because a profile has one business account and one agent.
    """

    compliance: Optional[Compliance] = None
    """
    Brand, campaign, and compliance documents lifted from all SMS markets to the
    profile root, so a caller finds everything in one place rather than walking
    channels.sms[n].compliance. Per-market compliance is always null in profile
    responses after the lift. Profile lists can include brands and campaigns but
    omit documents.
    """

    created_at: Optional[datetime] = None

    description: Optional[str] = None

    name: Optional[str] = None

    notifications: Optional[str] = None
    """
    Who is notified about this profile's events: ORGANIZATION, SENDER_PROFILE, or
    ORGANIZATION_AND_SENDER_PROFILE. Always present — a profile that never chose
    reports as ORGANIZATION, the value a create would send to get the default
    behaviour.
    """

    organization_id: Optional[str] = None

    short_name: Optional[str] = None