# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict, Literal, Annotated, TypeAliasType, TypeAlias

from typing import Optional, Union

from .._utils import PropertyInfo

from .template_definition_param import TemplateDefinitionParam

__all__ = ["TemplateUpdateParams", "Definition"]

class TemplateUpdateParams(TypedDict, total=False):
    category: Optional[Literal["MARKETING", "UTILITY", "AUTHENTICATION"]]
    """Template category: MARKETING, UTILITY, AUTHENTICATION"""

    definition: Optional[Definition]
    """Template definition including header, body, footer, and buttons"""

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

Definition: TypeAlias = Union[TemplateDefinitionParam, Optional[object]]