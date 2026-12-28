# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from datetime import datetime
from typing_extensions import TypeAlias

from .._models import BaseModel
from .stl_document import StlDocument
from .template_definition import TemplateDefinition
from .template_version_channel import TemplateVersionChannel

__all__ = ["TemplateVersion", "ChannelDefinitions", "Definition"]

ChannelDefinitions: TypeAlias = Union[TemplateDefinition, StlDocument]

Definition: TypeAlias = Union[TemplateDefinition, StlDocument, None]


class TemplateVersion(BaseModel):
    """One version of a template."""

    channel_definitions: Optional[Dict[str, ChannelDefinitions]] = None
    """
    For a template written as content (STL): the content of the channels that have
    their own, by channel. A channel not listed uses definition. Omitted when there
    is none.
    """

    channels: Optional[List[TemplateVersionChannel]] = None
    """The review on each channel, in canonical order: sms, whatsapp, rcs, mms.

    A channel whose content did not change is not reviewed again and stays on its
    older version, which is listed too.
    """

    definition: Optional[Definition] = None
    """The version's content"""

    status: Optional[str] = None
    """
    DRAFT for an edit not submitted yet, PENDING while it is in review, APPROVED
    once at least one channel approved it, REJECTED when no channel approved it or
    is reviewing it, or SUPERSEDED when a newer version replaced it before it was
    decided. A legacy template's is the template's own status.
    """

    submitted_at: Optional[datetime] = None
    """When it was submitted for review.

    Null for a draft, and for a legacy template, which does not record it.
    """

    version: Optional[int] = None
    """1 for the first version, counting up"""
