# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional, List

from .._models import BaseModel

from pydantic import Field as FieldInfo

from typing_extensions import TypeAliasType, TypeAlias

from .message_header_media import MessageHeaderMedia

from .message_button import MessageButton

from .message_media import MessageMedia

__all__ = ["MessageBody", "FlowResponse", "FlowResponseSentDmServicesCommonEntitiesMessageFlowResponse", "HeaderMedia"]

class FlowResponseSentDmServicesCommonEntitiesMessageFlowResponse(BaseModel):
    """The answers to a WhatsApp Flow, with the message the contact answered.

    The answers are kept as WhatsApp returned them,
    keyed by the Flow's own field names, which only the customer who built the Flow knows the meaning of.
    """
    answers: Optional[object] = None

    flow_id: Optional[str] = FieldInfo(alias = "flowId", default = None)
    """The Flow the message's button opened, as the message recorded it."""

    in_reply_to: Optional[str] = FieldInfo(alias = "inReplyTo", default = None)
    """
    The message whose Flow was submitted; null when the reply names none this
    customer sent.
    """

    template_id: Optional[str] = FieldInfo(alias = "templateId", default = None)
    """The template that message was sent from."""

FlowResponse: TypeAlias = Union[FlowResponseSentDmServicesCommonEntitiesMessageFlowResponse, Optional[object], None]

HeaderMedia: TypeAlias = Union[MessageHeaderMedia, Optional[object], None]

class MessageBody(BaseModel):
    """
    Structured message body format for database storage.
    Preserves channel-specific components (header, header media, body, footer, buttons, MMS subject
    and media).

    Persisted as the messageBody jsonb column on Messages. Every write path goes
    through MessageUtils.MessageBodyJsonOptions, which writes nulls, so the envelope shape is
    stable regardless of channel or status. Anything that rebuilds this object field by field — the
    four IMessageBodyStrategy implementations and MessageUtils.BuildSegmentBody — has to
    carry every member, or that member is silently dropped on whichever path forgot it.
    """
    buttons: Optional[List[MessageButton]] = None

    card_count: Optional[int] = FieldInfo(alias = "cardCount", default = None)
    """
    How many RCS rich cards the message sent in its card message: one is a
    standalone card, more is a carousel. Null on every other message, and on a card
    message recorded before it was kept (RcsBillingUnits then counts CardMedia).
    CardMedia cannot say it, as a card needs no image.
    """

    card_media: Optional[List[MessageMedia]] = FieldInfo(alias = "cardMedia", default = None)
    """
    The images and videos of the RCS rich cards a message sent, in card order; null
    on every other message. The cards' titles and descriptions are lines of Content
    and their suggestions are in Buttons, so history and the inbox show them as they
    show any message.

    Not Media: a replay resends that as the request's attachments
    (MessageReplayCommandBuilder), which would turn a card's picture into an MMS
    attachment or a WhatsApp header on the next attempt.
    """

    content: Optional[str] = None

    flow_response: Optional[FlowResponse] = FieldInfo(alias = "flowResponse", default = None)
    """
    WhatsApp only: what a contact submitted in a Flow, on the inbound message that
    carried it; null on every other message. Written once, when the inbound message
    is stored, so the outbound rebuilds never meet it.
    """

    footer: Optional[str] = None

    header: Optional[str] = None

    header_media: Optional[HeaderMedia] = FieldInfo(alias = "headerMedia", default = None)
    """The asset delivered on a media header, when the template has one.

    Deliberately a separate field rather than part of Header: that is rendered
    _text_ which RcsChannelOrchestrator prepends as a line of the body, so putting a
    URL there would leak a raw link into RCS and SMS transcripts. Keeping the asset
    out of the text means display surfaces can show the image while every text path
    stays clean.
    """

    media: Optional[List[MessageMedia]] = None
    """
    Media recorded with the message, including MMS attachments, RCS files and
    template media, and captured inbound attachments.

    Persisted rather than derived because a resend and a curfew release rebuild the
    send from the stored row — MessageReplayCommandBuilder reads templateId and
    templateVariables and nothing else — so media that lives only on the original
    request would silently turn a replayed MMS into a text message.
    """

    subject: Optional[str] = None
    """MMS subject line. Null on every other channel."""