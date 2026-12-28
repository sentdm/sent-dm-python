# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Optional
from typing_extensions import Annotated, TypeAlias, TypedDict

from .._utils import PropertyInfo
from .stl_document_param import StlDocumentParam
from .template_definition_param import TemplateDefinitionParam

__all__ = ["TemplateCreateParams", "Definition"]


class TemplateCreateParams(TypedDict, total=False):
    auto_create_for_sp: bool
    """
    Create this template automatically on every sender profile of the organization,
    now and in future (default: false). Accepted only from an organization that has
    been enabled for it, and only at creation — it cannot be changed afterwards.
    """

    category: Optional[str]
    """
    Template category: MARKETING, UTILITY, AUTHENTICATION (optional, auto-detected
    if not provided) When nonblank, use MARKETING, UTILITY or AUTHENTICATION.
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

    definition: Definition
    """
    A legacy definition, or an STL document (an object with `stlVersion`, see
    stl.schema.json). Legacy definitions are deprecated and stop being accepted on 1
    March 2027; write templates as STL (an object with `stlVersion`).
    """

    language: Optional[str]
    """Template language code (e.g., en_US) (optional, auto-detected if not provided)"""

    name: Optional[str]
    """Template display name (optional).

    When omitted or blank, a name is generated from the template's content. It can
    be changed afterwards with PUT /v3/templates/{id}. Up to 255 characters after
    trimming.
    """

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    submit_for_review: bool
    """Whether to submit the template for review after creation (default: false)"""

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]


Definition: TypeAlias = Union[TemplateDefinitionParam, StlDocumentParam]
