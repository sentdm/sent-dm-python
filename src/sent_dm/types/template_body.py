# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional, List

from .._models import BaseModel

from typing_extensions import TypeAliasType, TypeAlias

from .template_body_content import TemplateBodyContent

from pydantic import Field as FieldInfo

__all__ = ["TemplateBody", "Mms", "MmsTemplate", "MmsMedia", "MultiChannel", "MultiChannelTemplatesTemplateBodyContent", "MultiChannelTemplate", "Rcs", "RcsTemplatesTemplateBodyContent", "RcsTemplate", "SMS", "SMSTemplatesTemplateBodyContent", "SMSTemplate", "Whatsapp", "WhatsappTemplatesTemplateBodyContent", "WhatsappTemplate"]

class MmsTemplate(BaseModel):
    template: str

class MmsMedia(BaseModel):
    media: List[object]

Mms: TypeAlias = Union[MmsTemplate, MmsMedia, Optional[object], None]

class MultiChannelTemplatesTemplateBodyContent(TemplateBodyContent):
    template: str# type: ignore

class MultiChannelTemplate(BaseModel):
    template: str

MultiChannel: TypeAlias = Union[MultiChannelTemplatesTemplateBodyContent, Optional[MultiChannelTemplate], None]

class RcsTemplatesTemplateBodyContent(TemplateBodyContent):
    template: str# type: ignore

class RcsTemplate(BaseModel):
    template: str

Rcs: TypeAlias = Union[RcsTemplatesTemplateBodyContent, Optional[RcsTemplate], None]

class SMSTemplatesTemplateBodyContent(TemplateBodyContent):
    template: str# type: ignore

class SMSTemplate(BaseModel):
    template: str

SMS: TypeAlias = Union[SMSTemplatesTemplateBodyContent, Optional[SMSTemplate], None]

class WhatsappTemplatesTemplateBodyContent(TemplateBodyContent):
    template: str# type: ignore

class WhatsappTemplate(BaseModel):
    template: str

Whatsapp: TypeAlias = Union[WhatsappTemplatesTemplateBodyContent, Optional[WhatsappTemplate], None]

class TemplateBody(BaseModel):
    """
    Body section of a message template.

    A body picks one of two authoring strategies, and mixing them is refused
    (TemplateDefinitionValidator.HaveValidChannelConfiguration):
    a shared multiChannel body on its own, or
    an explicit sms + whatsapp pair, both present.

    multiChannel together with sms or whatsapp is rejected, and so is
    sms or whatsapp on its own — every template is expected to be deliverable on every
    channel. rcs is the one true override: it may accompany either strategy to vary the copy,
    but cannot stand alone.
    """
    mms: Optional[Mms] = None
    """MMS-specific content — subject, text and attachments.

    Like Rcs, an override that cannot stand on its own: a template still needs a
    MultiChannel body or the Sms + Whatsapp pair to be deliverable at all. Without
    this slot MMS renders the shared or SMS body, so it is only needed for
    MMS-specific copy, a subject or attachments. When present it replaces that body
    on MMS rather than adding to it.
    """

    multi_channel: Optional[MultiChannel] = FieldInfo(alias = "multiChannel", default = None)
    """The shared body, used for every channel.

    One half of the choice described above.
    """

    rcs: Optional[Rcs] = None
    """RCS-specific copy that overrides the chosen strategy for RCS only.

    The one true override: optional on top of either strategy, but it cannot be the
    only body present. Its length cap is the higher one described on Template.
    """

    sms: Optional[SMS] = None
    """The SMS body. It does not override multiChannel, it replaces it."""

    whatsapp: Optional[Whatsapp] = None
    """The WhatsApp body. It does not override multiChannel, it replaces it."""