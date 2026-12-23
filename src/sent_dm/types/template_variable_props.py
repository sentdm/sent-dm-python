# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["TemplateVariableProps"]


class TemplateVariableProps(BaseModel):
    alt: Optional[str] = None

    media_type: Optional[str] = FieldInfo(alias="mediaType", default=None)
    """Media format. A header media slot can supply a sample without a static URL."""

    regex: Optional[str] = None

    sample: Optional[str] = None
    """
    Example value substituted into the template when previewing it and when
    submitting it to Meta for review. Free text by nature, so the converter accepts
    a JSON number or boolean here and normalizes it — see
    JsonScalarToStringConverter for why — and guarantees it is always serialized
    back out as a JSON string.
    """

    short_url: Optional[str] = FieldInfo(alias="shortUrl", default=None)

    url: Optional[str] = None

    variable_type: Optional[str] = FieldInfo(alias="variableType", default=None)
