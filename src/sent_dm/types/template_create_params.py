# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Optional
from typing_extensions import Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo
from .any_template_definition_param import AnyTemplateDefinitionParam

__all__ = ["TemplateCreateParams"]


class TemplateCreateParams(TypedDict, total=False):
    auto_create_for_sp: bool
    """
    Create this template automatically on every sender profile of the organization,
    now and in future (default: false). Accepted only from an organization that has
    been enabled for it, and only at creation — it cannot be changed afterwards.
    """

    auto_reply_action: Optional[str]
    """Makes this template an auto-reply: the category of keyword it answers.

    `OPT_OUT` (STOP), `OPT_IN` (START), `HELP`, or `OTHER` for keywords of your own.
    Leave it out for an ordinary template, which never answers a keyword. Set at
    creation only. An auto-reply is written as a legacy `definition`, not an STL
    document, and its text cannot use variables: a keyword supplies no values.
    """

    auto_reply_channel: Optional[str]
    """Where the auto-reply applies: `sms`, `whatsapp` or `rcs`.

    Left out, it answers on the whole account. Set at creation only. Only with
    `auto_reply_action`.
    """

    auto_reply_keywords: Optional[SequenceNotStr[str]]
    """
    The words that trigger the auto-reply (for example `["HOURS", "OPEN"]`), matched
    on the whole message in any case. Required unless `auto_reply_channel` is given
    with `OPT_OUT`, `OPT_IN` or `HELP`, which then default to their standard words.
    On the whole account those standard words belong to Sent's default replies,
    which are added first when the account has none yet: edit the default with
    `PUT /v3/templates/{id}` to change what it says, or give words of your own here.
    Letters, digits, spaces, hyphens and underscores, up to 50 characters each and
    500 together. Only with `auto_reply_action`.
    """

    auto_reply_number_type: Optional[str]
    """
    Narrows an `sms` auto-reply to one type of number: `SHORT_CODE`,
    `SHORT_CODE_SHARED`, `TOLL_FREE`, `TEN_DLC`, `LOCAL`, `NATIONAL` or `MOBILE`.
    Only with `auto_reply_channel` `sms`.
    """

    auto_reply_sender: Optional[str]
    """
    Narrows an `sms` auto-reply to one number or short code the account holds (for
    example `+15550100200`). Only with `auto_reply_channel` `sms`.
    """

    category: Optional[str]
    """
    Template category: MARKETING, UTILITY, AUTHENTICATION (optional, auto-detected
    if not provided; an auto-reply is UTILITY) When nonblank, use MARKETING, UTILITY
    or AUTHENTICATION.
    """

    channel_definitions: Optional[Dict[str, Optional[object]]]
    """
    STL documents of channels that send content of their own instead of definition,
    by channel name (for example sms). Only with an STL definition; a null value
    gives that channel nothing of its own.
    """

    creation_source: Optional[str]
    """
    Reserved after trimming, ignoring case: from-org-template,
    from-inherited-template, from-agent and from-mcp.
    """

    definition: AnyTemplateDefinitionParam
    """
    What a template sends: a legacy definition, or an STL document (an object with
    `stlVersion`).
    """

    language: Optional[str]
    """Template language code (e.g., en_US) (optional, auto-detected if not provided)"""

    name: Optional[str]
    """Template display name (optional).

    When omitted or blank, a name is generated from the template's content, and an
    auto-reply is called `Auto-Reply (ACTION)`, for example `Auto-Reply (HELP)`. It
    can be changed afterwards with PUT /v3/templates/{id}. Up to 255 characters
    after trimming.
    """

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    submit_for_review: bool
    """Whether to submit the template for review after creation (default: false)"""

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]
