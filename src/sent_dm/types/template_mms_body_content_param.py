# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional

from .template_media_item_param import TemplateMediaItemParam
from .template_body_content_param import TemplateBodyContentParam

__all__ = ["TemplateMmsBodyContentParam"]


class TemplateMmsBodyContentParam(TemplateBodyContentParam, total=False):
    """Supply nonblank template text, one media item, or both."""

    media: Optional[Iterable[TemplateMediaItemParam]]
    """Attachments carried by every send on this template, in order.

    A per-send media_urls on the request replaces this list rather than adding to
    it, so a template can hold a default creative and a caller can still send
    something recipient-specific.
    """

    subject: Optional[str]
    """MMS subject line.

    Optional — most handsets render it above the body, some ignore it entirely.
    Deliberately its own field rather than riding TemplateHeader: the header is
    authored once and shared across every channel, and carries Meta's 60-character
    cap plus its no-newline, no-emoji text rules, none of which describe an MMS
    subject.
    """
