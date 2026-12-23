# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Required, TypedDict

from .template_variable_param import TemplateVariableParam

__all__ = ["TemplateFooterParam"]


class TemplateFooterParam(TypedDict, total=False):
    """Footer section of a message template"""

    template: Required[str]
    """Nonblank literal footer text. Placeholders are rejected."""

    type: Optional[str]
    """The type of footer (typically "text")"""

    variables: Optional[Iterable[TemplateVariableParam]]
    """Omit or pass an empty list. Footers do not support variables."""
