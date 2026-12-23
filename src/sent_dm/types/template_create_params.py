# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict, Literal, Annotated

from typing import Optional

from .template_definition_param import TemplateDefinitionParam

from .._utils import PropertyInfo

__all__ = ["TemplateCreateParams"]

class TemplateCreateParams(TypedDict, total=False):
    auto_create_for_sp: bool
    """
    Create this template automatically on every sender profile of the organization,
    now and in future (default: false). Accepted only from an organization that has
    been enabled for it, and only at creation — it cannot be changed afterwards.
    """

    category: Optional[Literal["MARKETING", "UTILITY", "AUTHENTICATION"]]
    """
    Template category: MARKETING, UTILITY, AUTHENTICATION (optional, auto-detected
    if not provided)
    """

    creation_source: Optional[str]
    """
    Reserved after trimming, ignoring case: from-org-template,
    from-inherited-template, from-agent and from-mcp.
    """

    definition: TemplateDefinitionParam
    """
    Complete definition of a message template including header, body, footer, and
    buttons
    """

    language: Optional[str]
    """Template language code (e.g., en_US) (optional, auto-detected if not provided)"""

    name: Optional[str]
    """Template display name (optional).

    When omitted or blank, a name is generated from the template's content. It can
    be changed afterwards with PUT /v3/templates/{id}.
    """

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    submit_for_review: bool
    """Whether to submit the template for review after creation (default: false)"""

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]