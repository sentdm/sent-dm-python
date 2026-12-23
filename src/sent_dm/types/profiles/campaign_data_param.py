# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Required, Annotated, TypedDict

from ..._utils import PropertyInfo
from .campaign_use_case_data_param import CampaignUseCaseDataParam

__all__ = ["CampaignDataParam"]


class CampaignDataParam(TypedDict, total=False):
    """Campaign data for create or update operation"""

    description: Required[str]
    """Campaign description"""

    name: Required[str]
    """Campaign name"""

    type: Required[str]
    """Campaign type (e.g., "KYC", "App").

    Still required of a caller, and consulted by nothing. It named the signup path
    that produced the campaign, was written to a column no query filters on, no TCR
    payload carries and no fee or status decision reads, and is now defaulted at the
    entity instead. It stays required so that a request which was valid before is
    still valid — dropping it would be the client-visible change, not keeping it.
    """

    use_cases: Required[Annotated[Iterable[CampaignUseCaseDataParam], PropertyInfo(alias="useCases")]]
    """List of use cases with sample messages"""

    help_keywords: Annotated[Optional[str], PropertyInfo(alias="helpKeywords")]
    """Required and nonblank for TCR applications.

    Comma-separated keywords that trigger help message (e.g., "HELP, INFO, SUPPORT")
    """

    help_message: Annotated[Optional[str], PropertyInfo(alias="helpMessage")]
    """Required and nonblank for TCR applications.

    Message sent when user requests help
    """

    message_flow: Annotated[Optional[str], PropertyInfo(alias="messageFlow")]
    """Required and nonblank for TCR applications.

    Description of how messages flow in the campaign
    """

    optin_keywords: Annotated[Optional[str], PropertyInfo(alias="optinKeywords")]
    """Required and nonblank for TCR applications.

    Comma-separated keywords that trigger opt-in (e.g., "YES, START, SUBSCRIBE")
    """

    optin_message: Annotated[Optional[str], PropertyInfo(alias="optinMessage")]
    """Required and nonblank for TCR applications. Message sent when user opts in"""

    optout_keywords: Annotated[Optional[str], PropertyInfo(alias="optoutKeywords")]
    """Required and nonblank for TCR applications.

    Comma-separated keywords that trigger opt-out (e.g., "STOP, UNSUBSCRIBE, END")
    """

    optout_message: Annotated[Optional[str], PropertyInfo(alias="optoutMessage")]
    """Required and nonblank for TCR applications. Message sent when user opts out"""

    privacy_policy_link: Annotated[Optional[str], PropertyInfo(alias="privacyPolicyLink")]
    """Required and nonblank for TCR applications. URL to privacy policy"""

    terms_and_conditions_link: Annotated[Optional[str], PropertyInfo(alias="termsAndConditionsLink")]
    """Required and nonblank for TCR applications. URL to terms and conditions"""

    volume: Optional[str]
    """Optional. If nonblank, supply a whole number from 1 through 2,147,483,647."""
