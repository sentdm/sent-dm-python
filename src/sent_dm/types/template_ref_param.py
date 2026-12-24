# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Optional
from typing_extensions import Required, TypeAlias, TypedDict

__all__ = ["TemplateRefParam", "UnionMember0", "UnionMember1", "UnionMember2"]


class UnionMember0(TypedDict, total=False):
    id: Required[str]

    name: Optional[str]
    """Template name (mutually exclusive with id and slug)"""

    parameters: Optional[Dict[str, str]]
    """Values by variable name.

    Omit or leave blank to use a configured default. Missing media slots are
    required only when all resolved channels are WhatsApp.
    """

    slug: Optional[str]
    """Trimmed and lowercased.

    If nonblank, use up to 100 letters, digits and underscores, starting with a
    letter or digit. A UUID must be supplied as id.
    """


class UnionMember1(TypedDict, total=False):
    slug: Required[str]

    id: Optional[str]
    """Template ID (mutually exclusive with slug and name)"""

    name: Optional[str]
    """Template name (mutually exclusive with id and slug)"""

    parameters: Optional[Dict[str, str]]
    """Values by variable name.

    Omit or leave blank to use a configured default. Missing media slots are
    required only when all resolved channels are WhatsApp.
    """


class UnionMember2(TypedDict, total=False):
    name: Required[str]

    id: Optional[str]
    """Template ID (mutually exclusive with slug and name)"""

    parameters: Optional[Dict[str, str]]
    """Values by variable name.

    Omit or leave blank to use a configured default. Missing media slots are
    required only when all resolved channels are WhatsApp.
    """

    slug: Optional[str]
    """Trimmed and lowercased.

    If nonblank, use up to 100 letters, digits and underscores, starting with a
    letter or digit. A UUID must be supplied as id.
    """


TemplateRefParam: TypeAlias = Union[UnionMember0, UnionMember1, UnionMember2]
