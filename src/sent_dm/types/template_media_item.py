# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["TemplateMediaItem"]


class TemplateMediaItem(BaseModel):
    """One attachment on an MMS template body."""

    media_type: Optional[str] = FieldInfo(alias="mediaType", default=None)
    """Optional, case-insensitive: image, video, document or contact."""

    url: Optional[str] = None
    """When supplied, use a public HTTPS URL with a DNS hostname.

    IP literals are refused.
    """
