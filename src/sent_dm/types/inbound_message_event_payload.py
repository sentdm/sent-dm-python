# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional, List

from .._models import BaseModel

from typing_extensions import TypeAliasType, TypeAlias

from .inbound_media import InboundMedia

__all__ = ["InboundMessageEventPayload", "FlowResponse", "FlowResponseSentDmServicesCommonServicesWebhooksContractsInboundFlowResponseWebhookPayload"]

class FlowResponseSentDmServicesCommonServicesWebhooksContractsInboundFlowResponseWebhookPayload(BaseModel):
    """The answers to a WhatsApp Flow and the message whose Flow was submitted."""
    answers: Optional[object] = None
    """The answers as WhatsApp returns them, keyed by the Flow's own field names."""

    flow_id: Optional[str] = None

    in_reply_to: Optional[str] = None
    """
    The Sent message whose Flow was submitted; null when the reply names none this
    account sent.
    """

    template_id: Optional[str] = None

FlowResponse: TypeAlias = Union[FlowResponseSentDmServicesCommonServicesWebhooksContractsInboundFlowResponseWebhookPayload, Optional[object], None]

class InboundMessageEventPayload(BaseModel):
    """Body of a message.received event.

    Delivered when a contact messages one of your numbers.
    """
    inbound_number: str
    """The contact's number in E.164 format, meaning the number the message came from."""

    received_at: str
    """When the message was received, in UTC (yyyy-MM-ddTHH:mm:ssZ)."""

    account_id: Optional[str] = None
    """The account the message belongs to."""

    channel: Optional[str] = None
    """The channel the message arrived on, for example sms or mms."""

    currency: Optional[str] = None
    """The currency of price: always USD. Sent with price and omitted without it."""

    flow_response: Optional[FlowResponse] = None
    """WhatsApp only: what the contact submitted in a Flow.

    Omitted on every other message, so their payloads keep the shape they have
    always had.
    """

    media: Optional[List[InboundMedia]] = None
    """
    Attachments the contact sent, present only on channels that carry them (mms
    today) and omitted otherwise. Some inbound MMS routes forward text only: their
    attachments are unavailable both here and on the stored message.

    Each url points at the carrier's own copy of the file — sent.dm records where
    the attachment is, not the attachment itself. The link is unauthenticated and
    expires on the carrier's schedule, which differs between them: assume days, not
    months. Download what you need on receipt; re-reading the message through GET
    /v3/messages/{id} returns the same stored link, not a fresh one, so once it
    lapses the entry remains with whatever the carrier declared about the file but
    the file is no longer reachable.
    """

    message_id: Optional[str] = None
    """The inbound message."""

    outbound_number: Optional[str] = None
    """Your number in E.164 format, meaning the number the message was addressed to."""

    price: Optional[float] = None
    """What receiving this message was charged, in USD. Omitted when it cost nothing."""

    referral: Union[object, Optional[object], None] = None
    """
    The ad the contact tapped to start the conversation, present only on whatsapp
    messages sent from a Click to WhatsApp ad and omitted entirely otherwise.

    This is Meta's referral object passed through unchanged, with Meta's field names
    and nesting: source_url, source_id, source_type, headline, body, media_type,
    image_url (image ads), video_url and thumbnail_url (video ads), ctwa_clid and
    welcome_message.text. Which fields appear is Meta's decision: ctwa_clid in
    particular is not sent for ads shown in WhatsApp Status, so treat every field as
    optional.
    """

    segments: Optional[int] = None
    """The segments Price was charged for: always 1 for a received message.

    Omitted with price.
    """

    sent_agent_id: Optional[str] = None
    """
    The Sent agent whose conversation this reply arrived in, when the contact is in
    one, as on the messages it sent. Absent otherwise.
    """

    sent_instance_id: Optional[str] = None
    """
    The conversation (agent × contact) the reply belongs to, when it belongs to one.
    """

    text: Optional[str] = None
    """The message body.

    Sent as null when the inbound message carried no text, for example a media-only
    message. The field is always present, so read it and check for null rather than
    checking whether the key exists.
    """

    updated_at: Optional[str] = None
    """When the message was received, in UTC (yyyy-MM-ddTHH:mm:ssZ).

    Same value as ReceivedAt, kept for envelope consistency with outbound events.
    """