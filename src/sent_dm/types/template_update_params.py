# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Optional
from typing_extensions import Annotated, TypeAlias, TypedDict

from .._utils import PropertyInfo
from .stl_document_param import StlDocumentParam
from .template_definition_param import TemplateDefinitionParam

__all__ = ["TemplateUpdateParams", "Definition"]


class TemplateUpdateParams(TypedDict, total=False):
    category: Optional[str]
    """
    Template category: MARKETING, UTILITY, AUTHENTICATION When nonblank, use
    MARKETING, UTILITY or AUTHENTICATION.
    """

    channel_definitions: Optional[Dict[str, Optional[object]]]
    """
    STL documents of channels that send content of their own instead of definition,
    by channel name (for example sms). STL templates only; a null value takes that
    channel's own document away.
    """

    definition: Optional[Definition]
    """
    A legacy definition (header, body, footer, buttons), or an STL document (an
    object with `stlVersion`, see stl.schema.json). An STL document is accepted on
    an STL template only. Legacy definitions are deprecated and stop being accepted
    on 1 March 2027; write templates as STL (an object with `stlVersion`).
    """

    language: Optional[str]
    """Template language code (e.g., en_US)"""

    name: Optional[str]
    """Display name.

    Legacy templates reserve the sent\\__ prefix, ignoring leading whitespace and
    case.
    """

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    submit_for_review: bool
    """Whether to submit the template for review after updating (default: false)"""

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]


Definition: TypeAlias = Union[TemplateDefinitionParam, StlDocumentParam]
