# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Optional

from .sender_profile_sms_param import SenderProfileSMSParam

from typing_extensions import TypeAliasType, TypeAlias, TypedDict

from .sender_profile_whatsapp_param import SenderProfileWhatsappParam

__all__ = ["SenderProfileChannelsParam", "SMS", "Whatsapp"]

SMS: TypeAlias = Union[SenderProfileSMSParam, Optional[object]]

Whatsapp: TypeAlias = Union[SenderProfileWhatsappParam, Optional[object]]

class SenderProfileChannelsParam(TypedDict, total=False):
    """The channels the profile sends on.

    Each is independently the profile's own or absent — none can be
    inherited, so none carries a mode and presence is the whole of the request.

    A profile can send SMS in several markets, but create takes one — the market it starts in.
    Further markets are added through POST /v3/channels/sms with x-profile-id, and a read returns
    them all as a list. Create stays singular permanently rather than being a list that accepts one entry:
    the constraint is in the type, and there is no later widening to break the contract.
    """
    rcs: Union[object, object, Optional[object], None]

    sms: Optional[SMS]
    """
    The market this profile starts sending SMS in — one country and number_type,
    which is also what the compliance block is answering for. Omit for a profile
    with no SMS sender of its own.
    """

    whatsapp: Optional[Whatsapp]
    """
    The profile's own WhatsApp Business Account, named by the two identifiers the
    organization cannot answer for you.

    No mode: a profile's WABA is its own or it has none. Sharing the organization's
    would mean sharing its inbox and its throughput, which makes the two
    indistinguishable to a recipient — so inheriting is not offered rather than
    refused.

    Everything derivable is derived. Whenever this block is present, the solution
    the account arrived through, the client business portfolio that owns it, the
    access token and that token's expiry are all resolved from the organization by
    IPartnerSolutionService.ResolveAccountCredentialsAsync — the first two off the
    org's shared-account listing, the token minted against the org's own solution.
    They were previously asked for and are no longer accepted: solution_id and
    owner_business_id are Meta's answer about provenance, so taking them from the
    caller let a request assert a partnership Meta disagreed with, and the listing
    has to be consulted regardless because it is what proves the account is one this
    organization may reach.

    No access token, and there never was one here: it is minted per client business
    portfolio and rotates roughly every sixty days, so a pasted value would be stale
    before it was useful. Asking a customer to mint a System User token in Meta
    Business Manager is skilled work in a console they were never meant to see, and
    it would say nothing about which solution the account came from or when it is
    revoked.
    """