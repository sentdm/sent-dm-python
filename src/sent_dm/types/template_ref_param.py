# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Optional
from typing_extensions import TypedDict

__all__ = ["TemplateRefParam"]


class TemplateRefParam(TypedDict, total=False):
    """
    SDK-style template reference: resolve by id, by slug or by name (exactly one), with optional parameters.
    """

    id: Optional[str]
    """Template ID (mutually exclusive with slug and name)"""

    name: Optional[str]
    """Template name (mutually exclusive with id and slug)"""

    parameters: Optional[Dict[str, str]]
    """Values by variable name.

    Omit or leave blank to use a configured default. Missing media slots are
    required only when all resolved channels are WhatsApp. At most 100 values of up
    to 4,096 characters each, and 32,768 characters over all names and values. A
    value is inserted as it is: a placeholder written inside one is sent as text.
    """

    slug: Optional[str]
    """Trimmed and lowercased.

    If nonblank, use up to 100 letters, digits and underscores, starting with a
    letter or digit. A UUID must be supplied as id.
    """
