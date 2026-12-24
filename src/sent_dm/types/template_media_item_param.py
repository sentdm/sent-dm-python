# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["TemplateMediaItemParam"]


class TemplateMediaItemParam(TypedDict, total=False):
    """One attachment on an MMS template body."""

    media_type: Annotated[Optional[str], PropertyInfo(alias="mediaType")]
    """Optional, case-insensitive: image, video, document or contact."""

    url: str
    """When supplied, use a public HTTPS URL with a DNS hostname.

    IP literals are refused.
    """
