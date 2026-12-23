# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional, Iterable, Union

from typing_extensions import TypedDict, Required, TypeAliasType, TypeAlias, Annotated

from .template_body_content_param import TemplateBodyContentParam

from .._utils import PropertyInfo

__all__ = ["TemplateBodyParam", "Mms", "MmsTemplate", "MmsMedia", "MultiChannel", "MultiChannelTemplatesTemplateBodyContent", "MultiChannelTemplate", "Rcs", "RcsTemplatesTemplateBodyContent", "RcsTemplate", "SMS", "SMSTemplatesTemplateBodyContent", "SMSTemplate", "Whatsapp", "WhatsappTemplatesTemplateBodyContent", "WhatsappTemplate"]

class MmsTemplate(TypedDict, total=False):
    template: Required[str]

class MmsMedia(TypedDict, total=False):
    media: Required[Iterable[object]]

Mms: TypeAlias = Union[MmsTemplate, MmsMedia, Optional[object]]

class MultiChannelTemplatesTemplateBodyContent(TemplateBodyContentParam, total=False):
    template: Required[str]# type: ignore

class MultiChannelTemplate(TypedDict, total=False):
    template: Required[str]

MultiChannel: TypeAlias = Union[MultiChannelTemplatesTemplateBodyContent, Optional[MultiChannelTemplate]]

class RcsTemplatesTemplateBodyContent(TemplateBodyContentParam, total=False):
    template: Required[str]# type: ignore

class RcsTemplate(TypedDict, total=False):
    template: Required[str]

Rcs: TypeAlias = Union[RcsTemplatesTemplateBodyContent, Optional[RcsTemplate]]

class SMSTemplatesTemplateBodyContent(TemplateBodyContentParam, total=False):
    template: Required[str]# type: ignore

class SMSTemplate(TypedDict, total=False):
    template: Required[str]

SMS: TypeAlias = Union[SMSTemplatesTemplateBodyContent, Optional[SMSTemplate]]

class WhatsappTemplatesTemplateBodyContent(TemplateBodyContentParam, total=False):
    template: Required[str]# type: ignore

class WhatsappTemplate(TypedDict, total=False):
    template: Required[str]

Whatsapp: TypeAlias = Union[WhatsappTemplatesTemplateBodyContent, Optional[WhatsappTemplate]]

class TemplateBodyParam(TypedDict, total=False):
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
    mms: Optional[Mms]
    """MMS-specific content — subject, text and attachments.

    Like Rcs, an override that cannot stand on its own: a template still needs a
    MultiChannel body or the Sms + Whatsapp pair to be deliverable at all. Without
    this slot MMS renders the shared or SMS body, so it is only needed for
    MMS-specific copy, a subject or attachments. When present it replaces that body
    on MMS rather than adding to it.
    """

    multi_channel: Annotated[Optional[MultiChannel], PropertyInfo(alias="multiChannel")]
    """The shared body, used for every channel.

    One half of the choice described above.
    """

    rcs: Optional[Rcs]
    """RCS-specific copy that overrides the chosen strategy for RCS only.

    The one true override: optional on top of either strategy, but it cannot be the
    only body present. Its length cap is the higher one described on Template.
    """

    sms: Optional[SMS]
    """The SMS body. It does not override multiChannel, it replaces it."""

    whatsapp: Optional[Whatsapp]
    """The WhatsApp body. It does not override multiChannel, it replaces it."""