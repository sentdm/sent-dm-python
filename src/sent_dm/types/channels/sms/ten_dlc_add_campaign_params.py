# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, Annotated, TypedDict

from ...._utils import PropertyInfo
from .ten_dlc_campaign_use_case_param import TenDlcCampaignUseCaseParam

__all__ = ["TenDlcAddCampaignParams"]


class TenDlcAddCampaignParams(TypedDict, total=False):
    description: Required[str]
    """What this programme sends.

    TCR description: what recipients will get and why, in a sentence. The only one
    of these TCR takes verbatim as a description of the programme, which is why it
    is asked for rather than derived from the customer's name.
    """

    help_keywords: Required[str]
    """Help keywords. TCR helpKeywords, comma separated, e.g. HELP,INFO."""

    help_message: Required[str]
    """Help reply. TCR helpMessage. Its presence is what sets subscriberHelp."""

    message_flow: Required[str]
    """Consent narrative.

    TCR messageFlow: how recipients opt in, in prose. Under 40 characters is
    refused, and carriers reject vague descriptions — say where opt-in happens, that
    the box is unchecked by default, and that consent is not a condition of
    purchase.
    """

    opt_in_keywords: Required[str]
    """Opt-in keywords. TCR optinKeywords, comma separated, e.g. START,YES."""

    opt_in_message: Required[str]
    """Opt-in confirmation.

    TCR optinMessage. Should state message frequency and that rates may apply. Its
    presence is what sets subscriberOptin.
    """

    opt_out_keywords: Required[str]
    """Opt-out keywords.

    TCR optoutKeywords, comma separated. STOP, END, CANCEL, UNSUBSCRIBE and QUIT are
    honoured regardless of what is declared.
    """

    opt_out_message: Required[str]
    """Opt-out confirmation.

    TCR optoutMessage. Its presence is what sets subscriberOptout.
    """

    privacy_policy_link: Required[str]
    """Privacy policy URL. TCR privacyPolicyLink."""

    terms_and_conditions_link: Required[str]
    """Terms and conditions URL. TCR termsAndConditionsLink."""

    use_cases: Required[Iterable[TenDlcCampaignUseCaseParam]]
    """Use cases.

    What the campaign sends, and an example of each. One to five entries; how they
    register is decided by volume, never declared.
    """

    volume: Required[str]
    """Expected daily volume.

    Required for a new campaign. Send the expected messages per day as a positive
    whole number in a string, e.g. "1000". Omit on a partial update to keep the
    stored value. Below 2000 messages per day the campaign registers as LOW_VOLUME.
    At or above that threshold the standard tier applies: a single use case or
    MIXED. Submission to TCR locks the volume tier.
    """

    idempotency_key: Required[Annotated[str, PropertyInfo(alias="Idempotency-Key")]]

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]
