# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

from typing import Optional, List

from .template_variable import TemplateVariable

__all__ = ["TemplateFooter"]

class TemplateFooter(BaseModel):
    """Footer section of a message template"""
    template: str
    """Nonblank literal footer text. Placeholders are rejected."""

    type: Optional[str] = None
    """The type of footer (typically "text")"""

    variables: Optional[List[TemplateVariable]] = None
    """Omit or pass an empty list. Footers do not support variables."""