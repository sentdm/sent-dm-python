# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from datetime import datetime
from typing_extensions import Literal, TypeAlias

from pydantic import Field as FieldInfo

from .._models import BaseModel
from .template_definition import TemplateDefinition

__all__ = [
    "Template",
    "ChannelDefinitions",
    "ChannelDefinitionsStlMessage",
    "ChannelDefinitionsStlMessageAuth",
    "ChannelDefinitionsStlMessageAuthApp",
    "ChannelDefinitionsStlMessageButton",
    "ChannelDefinitionsStlMessageButtonEvent",
    "ChannelDefinitionsStlMessageButtonLocation",
    "ChannelDefinitionsStlMessageCard",
    "ChannelDefinitionsStlMessageCardButton",
    "ChannelDefinitionsStlMessageCardButtonEvent",
    "ChannelDefinitionsStlMessageCardButtonLocation",
    "ChannelDefinitionsStlMessageCardLayout",
    "ChannelDefinitionsStlMessageCardMedia",
    "ChannelDefinitionsStlMessageCarousel",
    "ChannelDefinitionsStlMessageCarouselCard",
    "ChannelDefinitionsStlMessageCarouselCardButton",
    "ChannelDefinitionsStlMessageCarouselCardButtonEvent",
    "ChannelDefinitionsStlMessageCarouselCardButtonLocation",
    "ChannelDefinitionsStlMessageCarouselCardMedia",
    "ChannelDefinitionsStlMessageContact",
    "ChannelDefinitionsStlMessageLink",
    "ChannelDefinitionsStlMessageList",
    "ChannelDefinitionsStlMessageListSection",
    "ChannelDefinitionsStlMessageListSectionItem",
    "ChannelDefinitionsStlMessageLocation",
    "ChannelDefinitionsStlMessageMedia",
    "ChannelDefinitionsStlMessageOffer",
    "ChannelDefinitionsStlMessageTemplate",
    "ChannelDefinitionsStlMessageTemplateVariables",
    "Definition",
    "DefinitionStlMessage",
    "DefinitionStlMessageAuth",
    "DefinitionStlMessageAuthApp",
    "DefinitionStlMessageButton",
    "DefinitionStlMessageButtonEvent",
    "DefinitionStlMessageButtonLocation",
    "DefinitionStlMessageCard",
    "DefinitionStlMessageCardButton",
    "DefinitionStlMessageCardButtonEvent",
    "DefinitionStlMessageCardButtonLocation",
    "DefinitionStlMessageCardLayout",
    "DefinitionStlMessageCardMedia",
    "DefinitionStlMessageCarousel",
    "DefinitionStlMessageCarouselCard",
    "DefinitionStlMessageCarouselCardButton",
    "DefinitionStlMessageCarouselCardButtonEvent",
    "DefinitionStlMessageCarouselCardButtonLocation",
    "DefinitionStlMessageCarouselCardMedia",
    "DefinitionStlMessageContact",
    "DefinitionStlMessageLink",
    "DefinitionStlMessageList",
    "DefinitionStlMessageListSection",
    "DefinitionStlMessageListSectionItem",
    "DefinitionStlMessageLocation",
    "DefinitionStlMessageMedia",
    "DefinitionStlMessageOffer",
    "DefinitionStlMessageTemplate",
    "DefinitionStlMessageTemplateVariables",
    "Pending",
    "PendingChannelDefinitions",
    "PendingChannelDefinitionsStlMessage",
    "PendingChannelDefinitionsStlMessageAuth",
    "PendingChannelDefinitionsStlMessageAuthApp",
    "PendingChannelDefinitionsStlMessageButton",
    "PendingChannelDefinitionsStlMessageButtonEvent",
    "PendingChannelDefinitionsStlMessageButtonLocation",
    "PendingChannelDefinitionsStlMessageCard",
    "PendingChannelDefinitionsStlMessageCardButton",
    "PendingChannelDefinitionsStlMessageCardButtonEvent",
    "PendingChannelDefinitionsStlMessageCardButtonLocation",
    "PendingChannelDefinitionsStlMessageCardLayout",
    "PendingChannelDefinitionsStlMessageCardMedia",
    "PendingChannelDefinitionsStlMessageCarousel",
    "PendingChannelDefinitionsStlMessageCarouselCard",
    "PendingChannelDefinitionsStlMessageCarouselCardButton",
    "PendingChannelDefinitionsStlMessageCarouselCardButtonEvent",
    "PendingChannelDefinitionsStlMessageCarouselCardButtonLocation",
    "PendingChannelDefinitionsStlMessageCarouselCardMedia",
    "PendingChannelDefinitionsStlMessageContact",
    "PendingChannelDefinitionsStlMessageLink",
    "PendingChannelDefinitionsStlMessageList",
    "PendingChannelDefinitionsStlMessageListSection",
    "PendingChannelDefinitionsStlMessageListSectionItem",
    "PendingChannelDefinitionsStlMessageLocation",
    "PendingChannelDefinitionsStlMessageMedia",
    "PendingChannelDefinitionsStlMessageOffer",
    "PendingChannelDefinitionsStlMessageTemplate",
    "PendingChannelDefinitionsStlMessageTemplateVariables",
    "PendingDefinition",
    "PendingDefinitionStlMessage",
    "PendingDefinitionStlMessageAuth",
    "PendingDefinitionStlMessageAuthApp",
    "PendingDefinitionStlMessageButton",
    "PendingDefinitionStlMessageButtonEvent",
    "PendingDefinitionStlMessageButtonLocation",
    "PendingDefinitionStlMessageCard",
    "PendingDefinitionStlMessageCardButton",
    "PendingDefinitionStlMessageCardButtonEvent",
    "PendingDefinitionStlMessageCardButtonLocation",
    "PendingDefinitionStlMessageCardLayout",
    "PendingDefinitionStlMessageCardMedia",
    "PendingDefinitionStlMessageCarousel",
    "PendingDefinitionStlMessageCarouselCard",
    "PendingDefinitionStlMessageCarouselCardButton",
    "PendingDefinitionStlMessageCarouselCardButtonEvent",
    "PendingDefinitionStlMessageCarouselCardButtonLocation",
    "PendingDefinitionStlMessageCarouselCardMedia",
    "PendingDefinitionStlMessageContact",
    "PendingDefinitionStlMessageLink",
    "PendingDefinitionStlMessageList",
    "PendingDefinitionStlMessageListSection",
    "PendingDefinitionStlMessageListSectionItem",
    "PendingDefinitionStlMessageLocation",
    "PendingDefinitionStlMessageMedia",
    "PendingDefinitionStlMessageOffer",
    "PendingDefinitionStlMessageTemplate",
    "PendingDefinitionStlMessageTemplateVariables",
]


class ChannelDefinitionsStlMessageAuthApp(BaseModel):
    package_name: str = FieldInfo(alias="packageName")
    """Aliases: Package name.

    Group: Payments and authentication. Usage: Map it to the Android package name of
    the app that fills in the code. Name the app; never remove it.
    """

    signature_hash: str = FieldInfo(alias="signatureHash")
    """Aliases: App signature hash.

    Group: Payments and authentication. Usage: Map it to the app's 11-character
    signing-key hash, the one Android's SMS Retriever uses. Prove the app is the one
    named; never remove it.
    """


class ChannelDefinitionsStlMessageAuth(BaseModel):
    """Aliases: Authentication template.

    Group: Payments and authentication. Usage: Map it to the WhatsApp authentication template or an RCS one-time code read by the SMS Retriever API. Give the recipient a one-time code; where a channel has no code feature, a good candidate to fall back to a code in the body.
    """

    code: str
    """Aliases: OTP code.

    Group: Payments and authentication. Usage: Map it to the one-time code (on
    WhatsApp, the only variable). Give the recipient the code; never remove it.
    """

    method: Literal["otp"]
    """Aliases: OTP (otp).

    Group: Payments and authentication. Usage: Read it to choose the kind of
    authentication; STL 1.0 has one-time codes only. Never remove it.
    """

    apps: Optional[List[ChannelDefinitionsStlMessageAuthApp]] = None
    """Aliases: Supported apps, Autofill apps.

    Group: Payments and authentication. Usage: Map it to WhatsApp's supported apps
    for a one-tap button. Needed for one-tap; other channels ignore it today.
    """

    delivery: Optional[Literal["copyCode", "oneTap"]] = None
    """Aliases: OTP button; Copy code (copyCode); One-tap (oneTap).

    Group: Payments and authentication. Usage: Map it to the WhatsApp authentication
    button type. Let the recipient copy or autofill the code in one tap; drop it on
    channels without code buttons.
    """

    expiry_minutes: Optional[int] = FieldInfo(alias="expiryMinutes", default=None)
    """Aliases: Code expiration, Expiry note.

    Group: Payments and authentication. Usage: Map it to the expiry footer WhatsApp
    adds ("This code expires in 10 minutes."). Say how long the code lasts; other
    channels ignore it, since their text is the body.
    """

    label: Optional[str] = None
    """Aliases: Button label.

    Group: Payments and authentication. Usage: Map it to the label of the code
    button. Name the action; channels that set their own label ignore it.
    """

    security_note: Optional[bool] = FieldInfo(alias="securityNote", default=None)
    """Aliases: Security recommendation.

    Group: Payments and authentication. Usage: Map it to the security line WhatsApp
    adds after the code ("For your security, do not share this code."). Warn the
    recipient not to share the code; other channels ignore it, since their text is
    the body.
    """


class ChannelDefinitionsStlMessageButtonEvent(BaseModel):
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS create-calendar-event action adds. Save the event to the recipient's calendar; required for calendar.
    """

    end: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's end time.
    Place the event in the calendar; never remove it.
    """

    start: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's start time.
    Place the event in the calendar; never remove it.
    """

    title: str
    """Aliases: Event title.

    Group: Buttons and suggested replies. Usage: Map it to the event title (RCS up
    to 100 characters). Name the event; never remove it.
    """

    body: Optional[str] = None
    """Aliases: Event description.

    Group: Buttons and suggested replies. Usage: Map it to the event description
    (RCS up to 500 characters). Describe the event; a good candidate to remove when
    space is short.
    """


class ChannelDefinitionsStlMessageButtonLocation(BaseModel):
    latitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's latitude. Place the
    pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    longitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's longitude. Place
    the pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    address: Optional[str] = None
    """Aliases: Venue address.

    Group: Location and contact. Usage: Map it to the place's address (a Telegram
    venue's address). Describe where the place is; drop it where a channel shows the
    pin only.
    """

    name: Optional[str] = None
    """Aliases: Place name, Venue title.

    Group: Location and contact. Usage: Map it to the place's name (a Telegram
    venue's title). Name the place; drop it where a channel shows the pin only.
    """


class ChannelDefinitionsStlMessageButton(BaseModel):
    label: str
    """Aliases: Button label.

    Group: Buttons and suggested replies. Usage: Map it to the button's text. Name
    the action; never remove it, and shorten it to the channel's limit (25 on
    WhatsApp and RCS, 30 on Viber).
    """

    type: Literal["reply", "url", "call", "copyCode", "shareLocation", "viewLocation", "calendar", "flow"]
    """
    Aliases: Quick reply, Suggested reply, Callback (reply); URL button, Open URL,
    Mini App, Web app (url); Phone number, Dial (call); Copy code, Copy-text, Coupon
    code (copyCode); Share location, Request location (shareLocation); View location
    (viewLocation); Create calendar event (calendar); WhatsApp Flow (flow). Group:
    Buttons and suggested replies. Usage: Read it to pick the channel's button kind.
    Do the right thing on tap; drop the button where a channel lacks the kind.
    """

    code: Optional[str] = None
    """Aliases: Code.

    Group: Buttons and suggested replies. Usage: Map it to the code a copyCode
    button copies (WhatsApp up to 20 characters). Put the code on the clipboard;
    required for copyCode.
    """

    event: Optional[ChannelDefinitionsStlMessageButtonEvent] = None
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS
    create-calendar-event action adds. Save the event to the recipient's calendar;
    required for calendar.
    """

    flow_id: Optional[str] = FieldInfo(alias="flowId", default=None)
    """Aliases: Flow ID.

    Group: Buttons and suggested replies. Usage: Map it to the flow_id of a WhatsApp
    FLOW button: the id WhatsApp Manager shows for a Flow published on the WhatsApp
    account that sends the template. Open the Flow; required for flow. Only WhatsApp
    shows a flow button; drop it on every other channel.
    """

    location: Optional[ChannelDefinitionsStlMessageButtonLocation] = None

    open: Optional[Literal["browser", "webview"]] = None
    """Aliases: Webview (webview).

    Group: Buttons and suggested replies. Usage: Map it to the RCS browser or
    webview choice, or a Telegram Mini App for webview. Open the page in a browser
    or inside the chat; where a channel opens a browser only, a good candidate to
    remove.
    """

    payload: Optional[str] = None
    """Aliases: Postback data, Callback data.

    Group: Buttons and suggested replies. Usage: Send it back when a reply button is
    tapped (RCS up to 2,048 characters; Telegram 1–64 bytes). Tell the replies
    apart; where a channel sends back the label only, a good candidate to remove.
    """

    phone: Optional[str] = None
    """Aliases: Number.

    Group: Buttons and suggested replies. Usage: Map it to the number a call button
    dials (WhatsApp 20 characters). Start a phone call; required for call.
    """

    size: Optional[Literal["full", "half", "tall"]] = None
    """Aliases: Webview mode.

    Group: Buttons and suggested replies. Usage: Map it to the RCS webview mode.
    Size the in-chat page; drop it on every other channel.
    """

    url: Optional[object] = None
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the address a url button
    opens (WhatsApp up to 2,000 characters with 1 variable at the end; Viber 1,000).
    Open the page; required for url.
    """


class ChannelDefinitionsStlMessageCardButtonEvent(BaseModel):
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS create-calendar-event action adds. Save the event to the recipient's calendar; required for calendar.
    """

    end: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's end time.
    Place the event in the calendar; never remove it.
    """

    start: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's start time.
    Place the event in the calendar; never remove it.
    """

    title: str
    """Aliases: Event title.

    Group: Buttons and suggested replies. Usage: Map it to the event title (RCS up
    to 100 characters). Name the event; never remove it.
    """

    body: Optional[str] = None
    """Aliases: Event description.

    Group: Buttons and suggested replies. Usage: Map it to the event description
    (RCS up to 500 characters). Describe the event; a good candidate to remove when
    space is short.
    """


class ChannelDefinitionsStlMessageCardButtonLocation(BaseModel):
    latitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's latitude. Place the
    pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    longitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's longitude. Place
    the pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    address: Optional[str] = None
    """Aliases: Venue address.

    Group: Location and contact. Usage: Map it to the place's address (a Telegram
    venue's address). Describe where the place is; drop it where a channel shows the
    pin only.
    """

    name: Optional[str] = None
    """Aliases: Place name, Venue title.

    Group: Location and contact. Usage: Map it to the place's name (a Telegram
    venue's title). Name the place; drop it where a channel shows the pin only.
    """


class ChannelDefinitionsStlMessageCardButton(BaseModel):
    label: str
    """Aliases: Button label.

    Group: Buttons and suggested replies. Usage: Map it to the button's text. Name
    the action; never remove it, and shorten it to the channel's limit (25 on
    WhatsApp and RCS, 30 on Viber).
    """

    type: Literal["reply", "url", "call", "copyCode", "shareLocation", "viewLocation", "calendar", "flow"]
    """
    Aliases: Quick reply, Suggested reply, Callback (reply); URL button, Open URL,
    Mini App, Web app (url); Phone number, Dial (call); Copy code, Copy-text, Coupon
    code (copyCode); Share location, Request location (shareLocation); View location
    (viewLocation); Create calendar event (calendar); WhatsApp Flow (flow). Group:
    Buttons and suggested replies. Usage: Read it to pick the channel's button kind.
    Do the right thing on tap; drop the button where a channel lacks the kind.
    """

    code: Optional[str] = None
    """Aliases: Code.

    Group: Buttons and suggested replies. Usage: Map it to the code a copyCode
    button copies (WhatsApp up to 20 characters). Put the code on the clipboard;
    required for copyCode.
    """

    event: Optional[ChannelDefinitionsStlMessageCardButtonEvent] = None
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS
    create-calendar-event action adds. Save the event to the recipient's calendar;
    required for calendar.
    """

    flow_id: Optional[str] = FieldInfo(alias="flowId", default=None)
    """Aliases: Flow ID.

    Group: Buttons and suggested replies. Usage: Map it to the flow_id of a WhatsApp
    FLOW button: the id WhatsApp Manager shows for a Flow published on the WhatsApp
    account that sends the template. Open the Flow; required for flow. Only WhatsApp
    shows a flow button; drop it on every other channel.
    """

    location: Optional[ChannelDefinitionsStlMessageCardButtonLocation] = None

    open: Optional[Literal["browser", "webview"]] = None
    """Aliases: Webview (webview).

    Group: Buttons and suggested replies. Usage: Map it to the RCS browser or
    webview choice, or a Telegram Mini App for webview. Open the page in a browser
    or inside the chat; where a channel opens a browser only, a good candidate to
    remove.
    """

    payload: Optional[str] = None
    """Aliases: Postback data, Callback data.

    Group: Buttons and suggested replies. Usage: Send it back when a reply button is
    tapped (RCS up to 2,048 characters; Telegram 1–64 bytes). Tell the replies
    apart; where a channel sends back the label only, a good candidate to remove.
    """

    phone: Optional[str] = None
    """Aliases: Number.

    Group: Buttons and suggested replies. Usage: Map it to the number a call button
    dials (WhatsApp 20 characters). Start a phone call; required for call.
    """

    size: Optional[Literal["full", "half", "tall"]] = None
    """Aliases: Webview mode.

    Group: Buttons and suggested replies. Usage: Map it to the RCS webview mode.
    Size the in-chat page; drop it on every other channel.
    """

    url: Optional[object] = None
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the address a url button
    opens (WhatsApp up to 2,000 characters with 1 variable at the end; Viber 1,000).
    Open the page; required for url.
    """


class ChannelDefinitionsStlMessageCardLayout(BaseModel):
    """Aliases: Card layout.

    Group: Rich card. Usage: Map it to the RCS standalone card's orientation and media height. Arrange the card; drop it on every other channel.
    """

    media_height: Optional[Literal["short", "medium", "tall"]] = FieldInfo(alias="mediaHeight", default=None)
    """Aliases: Media height.

    Group: Rich card. Usage: Map it to the RCS media height (short 112, medium 168,
    tall 264 DP). Size the card's media; drop it elsewhere.
    """

    orientation: Optional[Literal["vertical", "horizontal"]] = None
    """Aliases: Card orientation.

    Group: Rich card. Usage: Map it to the RCS card orientation. Put the media above
    or beside the text; drop it elsewhere.
    """


class ChannelDefinitionsStlMessageCardMedia(BaseModel):
    type: Literal["image", "video", "audio", "document", "animation", "sticker", "voice", "videoNote", "livePhoto"]
    """
    Aliases: Picture, Photos (image); File (document); GIF (animation); Voice note
    (voice). Group: Media attachments. Usage: Read it to pick the channel's media
    kind. Show the file the right way; where a channel lacks the kind, fall back
    (voice and videoNote to audio and video, livePhoto to image, animation to video)
    or drop the item.
    """

    url: Union[str, object]
    """Aliases: Media URL.

    Group: Media attachments. Usage: Read it to fetch or upload the file for the
    channel. Point to the file; never remove it. May be a variable alone ({{name}})
    or contain variables, filled per send, so an approved template can send a
    different file each time.
    """

    thumbnail: Optional[str] = None
    """Aliases: Thumbnail.

    Group: Media attachments. Usage: Map it to the RCS thumbnail or the Viber video
    thumbnail. Show a preview while the file loads; drop it where a channel makes
    its own.
    """


class ChannelDefinitionsStlMessageCard(BaseModel):
    body: Optional[str] = None
    """Aliases: Card body.

    Group: Rich card. Usage: Map it to the card text (RCS description 2,000;
    WhatsApp card body 160; Viber content 1,000, 200 recommended). Describe the
    card; shorten it to the channel's limit.
    """

    buttons: Optional[List[ChannelDefinitionsStlMessageCardButton]] = None
    """Aliases: Card buttons, Card suggestions.

    Group: Rich card. Usage: Map each item to a card button (RCS up to 4, WhatsApp
    carousel up to 2). Let the recipient act on this card; past the limit, drop the
    last items.
    """

    layout: Optional[ChannelDefinitionsStlMessageCardLayout] = None
    """Aliases: Card layout.

    Group: Rich card. Usage: Map it to the RCS standalone card's orientation and
    media height. Arrange the card; drop it on every other channel.
    """

    media: Optional[ChannelDefinitionsStlMessageCardMedia] = None

    title: Optional[str] = None
    """Aliases: Title, Card title.

    Group: Rich card. Usage: Map it to the card title (RCS 200 characters; Viber
    38). Name the card; a good candidate to fold into the card text where a channel
    has no card title (WhatsApp).
    """


class ChannelDefinitionsStlMessageCarouselCardButtonEvent(BaseModel):
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS create-calendar-event action adds. Save the event to the recipient's calendar; required for calendar.
    """

    end: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's end time.
    Place the event in the calendar; never remove it.
    """

    start: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's start time.
    Place the event in the calendar; never remove it.
    """

    title: str
    """Aliases: Event title.

    Group: Buttons and suggested replies. Usage: Map it to the event title (RCS up
    to 100 characters). Name the event; never remove it.
    """

    body: Optional[str] = None
    """Aliases: Event description.

    Group: Buttons and suggested replies. Usage: Map it to the event description
    (RCS up to 500 characters). Describe the event; a good candidate to remove when
    space is short.
    """


class ChannelDefinitionsStlMessageCarouselCardButtonLocation(BaseModel):
    latitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's latitude. Place the
    pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    longitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's longitude. Place
    the pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    address: Optional[str] = None
    """Aliases: Venue address.

    Group: Location and contact. Usage: Map it to the place's address (a Telegram
    venue's address). Describe where the place is; drop it where a channel shows the
    pin only.
    """

    name: Optional[str] = None
    """Aliases: Place name, Venue title.

    Group: Location and contact. Usage: Map it to the place's name (a Telegram
    venue's title). Name the place; drop it where a channel shows the pin only.
    """


class ChannelDefinitionsStlMessageCarouselCardButton(BaseModel):
    label: str
    """Aliases: Button label.

    Group: Buttons and suggested replies. Usage: Map it to the button's text. Name
    the action; never remove it, and shorten it to the channel's limit (25 on
    WhatsApp and RCS, 30 on Viber).
    """

    type: Literal["reply", "url", "call", "copyCode", "shareLocation", "viewLocation", "calendar", "flow"]
    """
    Aliases: Quick reply, Suggested reply, Callback (reply); URL button, Open URL,
    Mini App, Web app (url); Phone number, Dial (call); Copy code, Copy-text, Coupon
    code (copyCode); Share location, Request location (shareLocation); View location
    (viewLocation); Create calendar event (calendar); WhatsApp Flow (flow). Group:
    Buttons and suggested replies. Usage: Read it to pick the channel's button kind.
    Do the right thing on tap; drop the button where a channel lacks the kind.
    """

    code: Optional[str] = None
    """Aliases: Code.

    Group: Buttons and suggested replies. Usage: Map it to the code a copyCode
    button copies (WhatsApp up to 20 characters). Put the code on the clipboard;
    required for copyCode.
    """

    event: Optional[ChannelDefinitionsStlMessageCarouselCardButtonEvent] = None
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS
    create-calendar-event action adds. Save the event to the recipient's calendar;
    required for calendar.
    """

    flow_id: Optional[str] = FieldInfo(alias="flowId", default=None)
    """Aliases: Flow ID.

    Group: Buttons and suggested replies. Usage: Map it to the flow_id of a WhatsApp
    FLOW button: the id WhatsApp Manager shows for a Flow published on the WhatsApp
    account that sends the template. Open the Flow; required for flow. Only WhatsApp
    shows a flow button; drop it on every other channel.
    """

    location: Optional[ChannelDefinitionsStlMessageCarouselCardButtonLocation] = None

    open: Optional[Literal["browser", "webview"]] = None
    """Aliases: Webview (webview).

    Group: Buttons and suggested replies. Usage: Map it to the RCS browser or
    webview choice, or a Telegram Mini App for webview. Open the page in a browser
    or inside the chat; where a channel opens a browser only, a good candidate to
    remove.
    """

    payload: Optional[str] = None
    """Aliases: Postback data, Callback data.

    Group: Buttons and suggested replies. Usage: Send it back when a reply button is
    tapped (RCS up to 2,048 characters; Telegram 1–64 bytes). Tell the replies
    apart; where a channel sends back the label only, a good candidate to remove.
    """

    phone: Optional[str] = None
    """Aliases: Number.

    Group: Buttons and suggested replies. Usage: Map it to the number a call button
    dials (WhatsApp 20 characters). Start a phone call; required for call.
    """

    size: Optional[Literal["full", "half", "tall"]] = None
    """Aliases: Webview mode.

    Group: Buttons and suggested replies. Usage: Map it to the RCS webview mode.
    Size the in-chat page; drop it on every other channel.
    """

    url: Optional[object] = None
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the address a url button
    opens (WhatsApp up to 2,000 characters with 1 variable at the end; Viber 1,000).
    Open the page; required for url.
    """


class ChannelDefinitionsStlMessageCarouselCardMedia(BaseModel):
    type: Literal["image", "video", "audio", "document", "animation", "sticker", "voice", "videoNote", "livePhoto"]
    """
    Aliases: Picture, Photos (image); File (document); GIF (animation); Voice note
    (voice). Group: Media attachments. Usage: Read it to pick the channel's media
    kind. Show the file the right way; where a channel lacks the kind, fall back
    (voice and videoNote to audio and video, livePhoto to image, animation to video)
    or drop the item.
    """

    url: Union[str, object]
    """Aliases: Media URL.

    Group: Media attachments. Usage: Read it to fetch or upload the file for the
    channel. Point to the file; never remove it. May be a variable alone ({{name}})
    or contain variables, filled per send, so an approved template can send a
    different file each time.
    """

    thumbnail: Optional[str] = None
    """Aliases: Thumbnail.

    Group: Media attachments. Usage: Map it to the RCS thumbnail or the Viber video
    thumbnail. Show a preview while the file loads; drop it where a channel makes
    its own.
    """


class ChannelDefinitionsStlMessageCarouselCard(BaseModel):
    body: Optional[str] = None
    """Aliases: Card body.

    Group: Rich card. Usage: Map it to the card text (RCS description 2,000;
    WhatsApp card body 160; Viber content 1,000, 200 recommended). Describe the
    card; shorten it to the channel's limit.
    """

    buttons: Optional[List[ChannelDefinitionsStlMessageCarouselCardButton]] = None
    """Aliases: Card buttons, Card suggestions.

    Group: Rich card. Usage: Map each item to a card button (RCS up to 4, WhatsApp
    carousel up to 2). Let the recipient act on this card; past the limit, drop the
    last items.
    """

    media: Optional[ChannelDefinitionsStlMessageCarouselCardMedia] = None

    title: Optional[str] = None
    """Aliases: Title, Card title.

    Group: Rich card. Usage: Map it to the card title (RCS 200 characters; Viber
    38). Name the card; a good candidate to fold into the card text where a channel
    has no card title (WhatsApp).
    """


class ChannelDefinitionsStlMessageCarousel(BaseModel):
    """Aliases: Carousel, Media card carousel, Rich media, Slideshow.

    Group: Carousel. Usage: Map it to the WhatsApp media card carousel, the RCS carousel, the Viber carousel or a Telegram media group or slideshow. Show several cards to swipe through; where a channel has no carousel, a good candidate to cut to its first card or to turn into a list.
    """

    cards: List[ChannelDefinitionsStlMessageCarouselCard]
    """Aliases: Cards.

    Group: Carousel. Usage: Map each item to one carousel card, in order. Show one
    swipeable card per item; past a channel's count (Viber 2–5), drop the last
    cards.
    """

    width: Optional[Literal["small", "medium"]] = None
    """Aliases: Card width.

    Group: Carousel. Usage: Map it to the RCS carousel card width (small 180 DP,
    medium 296 DP). Size the cards; drop it on every other channel.
    """


class ChannelDefinitionsStlMessageContact(BaseModel):
    name: str
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the contact card's name. Name the
    contact; never remove it.
    """

    phone: Optional[str] = None
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the contact card's phone number.
    Let the recipient save or call the number; keep it where the channel's card
    takes one.
    """


class ChannelDefinitionsStlMessageLink(BaseModel):
    """Aliases: Link preview, Rich link, URL message.

    Group: Other message types. Usage: Map it to an RCS link preview, an Apple rich link or a Viber URL message. Show a web page as a tappable preview; elsewhere a good candidate to simplify into the URL in the body.
    """

    url: str
    """Aliases: none.

    Group: Other message types. Usage: Map it to the previewed page's address. Open
    the page; never remove it.
    """


class ChannelDefinitionsStlMessageListSectionItem(BaseModel):
    id: str
    """Aliases: none.

    Group: Lists and pickers. Usage: Send it back as the answer when the option is
    picked. Keep it on every channel that has lists.
    """

    title: str
    """Aliases: Item title.

    Group: Lists and pickers. Usage: Map it to the option's text. Name the option;
    never remove it.
    """

    image: Optional[str] = None
    """Aliases: Item image.

    Group: Lists and pickers. Usage: Map it to the Apple list picker item image
    (60×60 pt, 180 px @3x). Show a picture beside the option; drop it on Viber.
    """

    subtitle: Optional[str] = None
    """Aliases: Item subtitle.

    Group: Lists and pickers. Usage: Map it to the WhatsApp list row description (72
    characters) or the Apple list picker item subtitle. Add a second line to the
    option; drop it on Viber.
    """


class ChannelDefinitionsStlMessageListSection(BaseModel):
    items: List[ChannelDefinitionsStlMessageListSectionItem]
    """Aliases: Selectable replies, Items.

    Group: Lists and pickers. Usage: Map each item to one list option. Show the
    options to pick from; past a channel's count (Viber 2–5), drop the last items.
    """

    multiple: Optional[bool] = None
    """Aliases: Multi-select.

    Group: Lists and pickers. Usage: Map it to the Apple per-section multi-select
    flag. Let the recipient pick more than one option; where a channel allows one
    pick only, a good candidate to remove.
    """

    title: Optional[str] = None
    """Aliases: Section title.

    Group: Lists and pickers. Usage: Map it to the Apple list picker section title.
    Name a group of options; drop it where a channel has no sections.
    """


class ChannelDefinitionsStlMessageList(BaseModel):
    """Aliases: List message, List picker.

    Group: Lists and pickers. Usage: Map it to the Viber list message or the Apple list picker; the body is the list's prompt. Let the recipient pick from a menu; elsewhere a good candidate to simplify into reply buttons or numbered lines in the body.
    """

    sections: List[ChannelDefinitionsStlMessageListSection]
    """Aliases: Sections.

    Group: Lists and pickers. Usage: Map each item to an Apple list picker section;
    Viber takes one section. Group the options; merge them into one section where a
    channel has no sections.
    """


class ChannelDefinitionsStlMessageLocation(BaseModel):
    latitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's latitude. Place the
    pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    longitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's longitude. Place
    the pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    address: Optional[str] = None
    """Aliases: Venue address.

    Group: Location and contact. Usage: Map it to the place's address (a Telegram
    venue's address). Describe where the place is; drop it where a channel shows the
    pin only.
    """

    name: Optional[str] = None
    """Aliases: Place name, Venue title.

    Group: Location and contact. Usage: Map it to the place's name (a Telegram
    venue's title). Name the place; drop it where a channel shows the pin only.
    """


class ChannelDefinitionsStlMessageMedia(BaseModel):
    type: Literal["image", "video", "audio", "document", "animation", "sticker", "voice", "videoNote", "livePhoto"]
    """
    Aliases: Picture, Photos (image); File (document); GIF (animation); Voice note
    (voice). Group: Media attachments. Usage: Read it to pick the channel's media
    kind. Show the file the right way; where a channel lacks the kind, fall back
    (voice and videoNote to audio and video, livePhoto to image, animation to video)
    or drop the item.
    """

    url: Union[str, object]
    """Aliases: Media URL.

    Group: Media attachments. Usage: Read it to fetch or upload the file for the
    channel. Point to the file; never remove it. May be a variable alone ({{name}})
    or contain variables, filled per send, so an approved template can send a
    different file each time.
    """

    thumbnail: Optional[str] = None
    """Aliases: Thumbnail.

    Group: Media attachments. Usage: Map it to the RCS thumbnail or the Viber video
    thumbnail. Show a preview while the file loads; drop it where a channel makes
    its own.
    """


class ChannelDefinitionsStlMessageOffer(BaseModel):
    """Aliases: Limited-time offer.

    Group: Commerce and offers. Usage: Map it to the WhatsApp limited-time offer's expiry date and countdown timer; elsewhere write the expiry as a date in the body. Show how long an offer lasts; elsewhere a good candidate to simplify into a date in the body.
    """

    countdown: Optional[bool] = None
    """Aliases: Countdown timer.

    Group: Commerce and offers. Usage: Map it to the offer's countdown timer
    (WhatsApp's has_expiration). Show the time left; false shows no expiry, and an
    offer without a countdown may leave out expiry.
    """

    expiry: Union[str, object, None] = None
    """Aliases: Expiry date.

    Group: Commerce and offers. Usage: Map it to the offer's expiry date. Say when
    the offer ends. May be a variable ({{name}}) filled with an ISO 8601 date-time
    per send. Required unless countdown is false.
    """


class ChannelDefinitionsStlMessageTemplateVariables(BaseModel):
    example: str
    """Aliases: Sample value.

    Group: Approved templates and free-form messages. Usage: Send it as the
    variable's sample for template review, and show it in previews. Not needed on
    free-form channels.
    """

    default: Optional[str] = None
    """Aliases: Fallback value, Saved value.

    Group: Approved templates and free-form messages. Usage: Fill the variable with
    it when a send gives no value, so the variable is optional; a send that gives
    one overrides it. Leave it out to make every send give a value.
    """

    pattern: Optional[str] = None
    """Aliases: Format, Validation, Regex.

    Group: Approved templates and free-form messages. Usage: Refuse a send whose
    value for the variable does not match this regular expression, which is not
    anchored: write ^ and $ to match the whole value. The example and the default
    must match it. Only for a variable standing for text; a file's address, a
    coordinate or a date-time has its own format.
    """


class ChannelDefinitionsStlMessageTemplate(BaseModel):
    """Aliases: Message template, Templates.

    Group: Approved templates and free-form messages. Usage: Map it to the channel's template object where one exists (WhatsApp; Viber in Russia, Ukraine and Belarus) to submit for approval; free-form channels read only its variables. Leave it out for a free-form message.
    """

    category: Optional[Literal["marketing", "utility", "authentication"]] = None
    """Aliases: Template category.

    Group: Approved templates and free-form messages. Usage: Map it to the template
    category for review, and check category-only features against it (a carousel is
    marketing only; a location header is utility and marketing only). Drop it on
    free-form channels.
    """

    name: Optional[str] = None
    """Aliases: Template name.

    Group: Approved templates and free-form messages. Usage: Map it to the template
    name when submitting for approval. Not used on free-form channels; drop it
    there.
    """

    variables: Optional[Dict[str, ChannelDefinitionsStlMessageTemplateVariables]] = None
    """Aliases: Variables.

    Group: Approved templates and free-form messages. Usage: Read it to find each
    {{name}} in the text and its example value; send the examples for template
    review and fill the real values at send time. Keep it on every channel that
    sends personalized text.
    """


class ChannelDefinitionsStlMessage(BaseModel):
    """One message written in STL.

    Shared properties work on every channel that has the feature; x_<channel> blocks hold features only one channel has. Channel limits live in the descriptions, not in the shared properties, because they differ per channel. Extension blocks do encode their channel's limits.
    """

    body: str
    """Aliases: Body, SMS body, Text, Caption, Content, Description, Prompt, Paragraph.

    Group: Text and length limits. Usage: Map it to the channel's main text field
    (body, text, caption, card description or list prompt). Show the main message
    text; every channel supports it, so never remove it.
    """

    stl_version: Literal["1.0"] = FieldInfo(alias="stlVersion")
    """Aliases: none.

    Group: none (document). Usage: Read it first to choose the parsing rules for the
    rest of the message. Never remove it.
    """

    auth: Optional[ChannelDefinitionsStlMessageAuth] = None
    """Aliases: Authentication template.

    Group: Payments and authentication. Usage: Map it to the WhatsApp authentication
    template or an RCS one-time code read by the SMS Retriever API. Give the
    recipient a one-time code; where a channel has no code feature, a good candidate
    to fall back to a code in the body.
    """

    buttons: Optional[List[ChannelDefinitionsStlMessageButton]] = None
    """Aliases: Buttons, Suggestions, Suggested actions, Keyboards, CTA.

    Group: Buttons and suggested replies. Usage: Map each item to the channel's
    buttons, suggestions, keyboard or quick replies. Let the recipient reply or act
    in one tap; past a channel's limit, drop the last items first. Where a channel
    lacks a type, put its link, number or code in the body, or drop it.
    """

    card: Optional[ChannelDefinitionsStlMessageCard] = None

    carousel: Optional[ChannelDefinitionsStlMessageCarousel] = None
    """Aliases: Carousel, Media card carousel, Rich media, Slideshow.

    Group: Carousel. Usage: Map it to the WhatsApp media card carousel, the RCS
    carousel, the Viber carousel or a Telegram media group or slideshow. Show
    several cards to swipe through; where a channel has no carousel, a good
    candidate to cut to its first card or to turn into a list.
    """

    contact: Optional[ChannelDefinitionsStlMessageContact] = None

    footer: Optional[str] = None
    """Aliases: Footer.

    Group: Footer. Usage: Map it to the WhatsApp footer. Show a short static note
    under the body; a good candidate for removal, or for folding into the body,
    elsewhere.
    """

    format: Optional[Literal["plain", "markdown"]] = None
    """Aliases: Formatting; Markdown (markdown).

    Group: Text formatting. Usage: Read it to turn STL marks in the text into the
    channel's markup. Where a channel has no formatting, strip the marks and keep
    the words; a good candidate to simplify to plain.
    """

    header: Optional[str] = None
    """Aliases: Header, Bubble title.

    Group: Header. Usage: Map it to the WhatsApp text header, the RCS card title, or
    the Apple bubble title (on a text message, its bold subject). Show a short title
    above the body; a good candidate to fold into the first line of the body where a
    channel has no header.
    """

    link: Optional[ChannelDefinitionsStlMessageLink] = None
    """Aliases: Link preview, Rich link, URL message.

    Group: Other message types. Usage: Map it to an RCS link preview, an Apple rich
    link or a Viber URL message. Show a web page as a tappable preview; elsewhere a
    good candidate to simplify into the URL in the body.
    """

    list: Optional[ChannelDefinitionsStlMessageList] = None
    """Aliases: List message, List picker.

    Group: Lists and pickers. Usage: Map it to the Viber list message or the Apple
    list picker; the body is the list's prompt. Let the recipient pick from a menu;
    elsewhere a good candidate to simplify into reply buttons or numbered lines in
    the body.
    """

    location: Optional[ChannelDefinitionsStlMessageLocation] = None

    media: Optional[List[ChannelDefinitionsStlMessageMedia]] = None
    """Aliases: Media, Attachments, Header media, Media group.

    Group: Media attachments. Usage: Map each item to the channel's media field
    (header media, attachment, picture, file, or a Telegram media group). Show files
    with the message; where a channel takes fewer items, send the rest as messages
    of their own or drop them.
    """

    offer: Optional[ChannelDefinitionsStlMessageOffer] = None
    """Aliases: Limited-time offer.

    Group: Commerce and offers. Usage: Map it to the WhatsApp limited-time offer's
    expiry date and countdown timer; elsewhere write the expiry as a date in the
    body. Show how long an offer lasts; elsewhere a good candidate to simplify into
    a date in the body.
    """

    subject: Optional[str] = None
    """Aliases: Subject, MMS subject.

    Group: Header. Usage: Map it to the MMS subject line. Show a short line above
    the message where the channel has a subject; channels without one ignore it, so
    never fold it into the body.
    """

    template: Optional[ChannelDefinitionsStlMessageTemplate] = None
    """Aliases: Message template, Templates.

    Group: Approved templates and free-form messages. Usage: Map it to the channel's
    template object where one exists (WhatsApp; Viber in Russia, Ukraine and
    Belarus) to submit for approval; free-form channels read only its variables.
    Leave it out for a free-form message.
    """


ChannelDefinitions: TypeAlias = Union[TemplateDefinition, ChannelDefinitionsStlMessage]


class DefinitionStlMessageAuthApp(BaseModel):
    package_name: str = FieldInfo(alias="packageName")
    """Aliases: Package name.

    Group: Payments and authentication. Usage: Map it to the Android package name of
    the app that fills in the code. Name the app; never remove it.
    """

    signature_hash: str = FieldInfo(alias="signatureHash")
    """Aliases: App signature hash.

    Group: Payments and authentication. Usage: Map it to the app's 11-character
    signing-key hash, the one Android's SMS Retriever uses. Prove the app is the one
    named; never remove it.
    """


class DefinitionStlMessageAuth(BaseModel):
    """Aliases: Authentication template.

    Group: Payments and authentication. Usage: Map it to the WhatsApp authentication template or an RCS one-time code read by the SMS Retriever API. Give the recipient a one-time code; where a channel has no code feature, a good candidate to fall back to a code in the body.
    """

    code: str
    """Aliases: OTP code.

    Group: Payments and authentication. Usage: Map it to the one-time code (on
    WhatsApp, the only variable). Give the recipient the code; never remove it.
    """

    method: Literal["otp"]
    """Aliases: OTP (otp).

    Group: Payments and authentication. Usage: Read it to choose the kind of
    authentication; STL 1.0 has one-time codes only. Never remove it.
    """

    apps: Optional[List[DefinitionStlMessageAuthApp]] = None
    """Aliases: Supported apps, Autofill apps.

    Group: Payments and authentication. Usage: Map it to WhatsApp's supported apps
    for a one-tap button. Needed for one-tap; other channels ignore it today.
    """

    delivery: Optional[Literal["copyCode", "oneTap"]] = None
    """Aliases: OTP button; Copy code (copyCode); One-tap (oneTap).

    Group: Payments and authentication. Usage: Map it to the WhatsApp authentication
    button type. Let the recipient copy or autofill the code in one tap; drop it on
    channels without code buttons.
    """

    expiry_minutes: Optional[int] = FieldInfo(alias="expiryMinutes", default=None)
    """Aliases: Code expiration, Expiry note.

    Group: Payments and authentication. Usage: Map it to the expiry footer WhatsApp
    adds ("This code expires in 10 minutes."). Say how long the code lasts; other
    channels ignore it, since their text is the body.
    """

    label: Optional[str] = None
    """Aliases: Button label.

    Group: Payments and authentication. Usage: Map it to the label of the code
    button. Name the action; channels that set their own label ignore it.
    """

    security_note: Optional[bool] = FieldInfo(alias="securityNote", default=None)
    """Aliases: Security recommendation.

    Group: Payments and authentication. Usage: Map it to the security line WhatsApp
    adds after the code ("For your security, do not share this code."). Warn the
    recipient not to share the code; other channels ignore it, since their text is
    the body.
    """


class DefinitionStlMessageButtonEvent(BaseModel):
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS create-calendar-event action adds. Save the event to the recipient's calendar; required for calendar.
    """

    end: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's end time.
    Place the event in the calendar; never remove it.
    """

    start: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's start time.
    Place the event in the calendar; never remove it.
    """

    title: str
    """Aliases: Event title.

    Group: Buttons and suggested replies. Usage: Map it to the event title (RCS up
    to 100 characters). Name the event; never remove it.
    """

    body: Optional[str] = None
    """Aliases: Event description.

    Group: Buttons and suggested replies. Usage: Map it to the event description
    (RCS up to 500 characters). Describe the event; a good candidate to remove when
    space is short.
    """


class DefinitionStlMessageButtonLocation(BaseModel):
    latitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's latitude. Place the
    pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    longitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's longitude. Place
    the pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    address: Optional[str] = None
    """Aliases: Venue address.

    Group: Location and contact. Usage: Map it to the place's address (a Telegram
    venue's address). Describe where the place is; drop it where a channel shows the
    pin only.
    """

    name: Optional[str] = None
    """Aliases: Place name, Venue title.

    Group: Location and contact. Usage: Map it to the place's name (a Telegram
    venue's title). Name the place; drop it where a channel shows the pin only.
    """


class DefinitionStlMessageButton(BaseModel):
    label: str
    """Aliases: Button label.

    Group: Buttons and suggested replies. Usage: Map it to the button's text. Name
    the action; never remove it, and shorten it to the channel's limit (25 on
    WhatsApp and RCS, 30 on Viber).
    """

    type: Literal["reply", "url", "call", "copyCode", "shareLocation", "viewLocation", "calendar", "flow"]
    """
    Aliases: Quick reply, Suggested reply, Callback (reply); URL button, Open URL,
    Mini App, Web app (url); Phone number, Dial (call); Copy code, Copy-text, Coupon
    code (copyCode); Share location, Request location (shareLocation); View location
    (viewLocation); Create calendar event (calendar); WhatsApp Flow (flow). Group:
    Buttons and suggested replies. Usage: Read it to pick the channel's button kind.
    Do the right thing on tap; drop the button where a channel lacks the kind.
    """

    code: Optional[str] = None
    """Aliases: Code.

    Group: Buttons and suggested replies. Usage: Map it to the code a copyCode
    button copies (WhatsApp up to 20 characters). Put the code on the clipboard;
    required for copyCode.
    """

    event: Optional[DefinitionStlMessageButtonEvent] = None
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS
    create-calendar-event action adds. Save the event to the recipient's calendar;
    required for calendar.
    """

    flow_id: Optional[str] = FieldInfo(alias="flowId", default=None)
    """Aliases: Flow ID.

    Group: Buttons and suggested replies. Usage: Map it to the flow_id of a WhatsApp
    FLOW button: the id WhatsApp Manager shows for a Flow published on the WhatsApp
    account that sends the template. Open the Flow; required for flow. Only WhatsApp
    shows a flow button; drop it on every other channel.
    """

    location: Optional[DefinitionStlMessageButtonLocation] = None

    open: Optional[Literal["browser", "webview"]] = None
    """Aliases: Webview (webview).

    Group: Buttons and suggested replies. Usage: Map it to the RCS browser or
    webview choice, or a Telegram Mini App for webview. Open the page in a browser
    or inside the chat; where a channel opens a browser only, a good candidate to
    remove.
    """

    payload: Optional[str] = None
    """Aliases: Postback data, Callback data.

    Group: Buttons and suggested replies. Usage: Send it back when a reply button is
    tapped (RCS up to 2,048 characters; Telegram 1–64 bytes). Tell the replies
    apart; where a channel sends back the label only, a good candidate to remove.
    """

    phone: Optional[str] = None
    """Aliases: Number.

    Group: Buttons and suggested replies. Usage: Map it to the number a call button
    dials (WhatsApp 20 characters). Start a phone call; required for call.
    """

    size: Optional[Literal["full", "half", "tall"]] = None
    """Aliases: Webview mode.

    Group: Buttons and suggested replies. Usage: Map it to the RCS webview mode.
    Size the in-chat page; drop it on every other channel.
    """

    url: Optional[object] = None
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the address a url button
    opens (WhatsApp up to 2,000 characters with 1 variable at the end; Viber 1,000).
    Open the page; required for url.
    """


class DefinitionStlMessageCardButtonEvent(BaseModel):
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS create-calendar-event action adds. Save the event to the recipient's calendar; required for calendar.
    """

    end: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's end time.
    Place the event in the calendar; never remove it.
    """

    start: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's start time.
    Place the event in the calendar; never remove it.
    """

    title: str
    """Aliases: Event title.

    Group: Buttons and suggested replies. Usage: Map it to the event title (RCS up
    to 100 characters). Name the event; never remove it.
    """

    body: Optional[str] = None
    """Aliases: Event description.

    Group: Buttons and suggested replies. Usage: Map it to the event description
    (RCS up to 500 characters). Describe the event; a good candidate to remove when
    space is short.
    """


class DefinitionStlMessageCardButtonLocation(BaseModel):
    latitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's latitude. Place the
    pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    longitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's longitude. Place
    the pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    address: Optional[str] = None
    """Aliases: Venue address.

    Group: Location and contact. Usage: Map it to the place's address (a Telegram
    venue's address). Describe where the place is; drop it where a channel shows the
    pin only.
    """

    name: Optional[str] = None
    """Aliases: Place name, Venue title.

    Group: Location and contact. Usage: Map it to the place's name (a Telegram
    venue's title). Name the place; drop it where a channel shows the pin only.
    """


class DefinitionStlMessageCardButton(BaseModel):
    label: str
    """Aliases: Button label.

    Group: Buttons and suggested replies. Usage: Map it to the button's text. Name
    the action; never remove it, and shorten it to the channel's limit (25 on
    WhatsApp and RCS, 30 on Viber).
    """

    type: Literal["reply", "url", "call", "copyCode", "shareLocation", "viewLocation", "calendar", "flow"]
    """
    Aliases: Quick reply, Suggested reply, Callback (reply); URL button, Open URL,
    Mini App, Web app (url); Phone number, Dial (call); Copy code, Copy-text, Coupon
    code (copyCode); Share location, Request location (shareLocation); View location
    (viewLocation); Create calendar event (calendar); WhatsApp Flow (flow). Group:
    Buttons and suggested replies. Usage: Read it to pick the channel's button kind.
    Do the right thing on tap; drop the button where a channel lacks the kind.
    """

    code: Optional[str] = None
    """Aliases: Code.

    Group: Buttons and suggested replies. Usage: Map it to the code a copyCode
    button copies (WhatsApp up to 20 characters). Put the code on the clipboard;
    required for copyCode.
    """

    event: Optional[DefinitionStlMessageCardButtonEvent] = None
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS
    create-calendar-event action adds. Save the event to the recipient's calendar;
    required for calendar.
    """

    flow_id: Optional[str] = FieldInfo(alias="flowId", default=None)
    """Aliases: Flow ID.

    Group: Buttons and suggested replies. Usage: Map it to the flow_id of a WhatsApp
    FLOW button: the id WhatsApp Manager shows for a Flow published on the WhatsApp
    account that sends the template. Open the Flow; required for flow. Only WhatsApp
    shows a flow button; drop it on every other channel.
    """

    location: Optional[DefinitionStlMessageCardButtonLocation] = None

    open: Optional[Literal["browser", "webview"]] = None
    """Aliases: Webview (webview).

    Group: Buttons and suggested replies. Usage: Map it to the RCS browser or
    webview choice, or a Telegram Mini App for webview. Open the page in a browser
    or inside the chat; where a channel opens a browser only, a good candidate to
    remove.
    """

    payload: Optional[str] = None
    """Aliases: Postback data, Callback data.

    Group: Buttons and suggested replies. Usage: Send it back when a reply button is
    tapped (RCS up to 2,048 characters; Telegram 1–64 bytes). Tell the replies
    apart; where a channel sends back the label only, a good candidate to remove.
    """

    phone: Optional[str] = None
    """Aliases: Number.

    Group: Buttons and suggested replies. Usage: Map it to the number a call button
    dials (WhatsApp 20 characters). Start a phone call; required for call.
    """

    size: Optional[Literal["full", "half", "tall"]] = None
    """Aliases: Webview mode.

    Group: Buttons and suggested replies. Usage: Map it to the RCS webview mode.
    Size the in-chat page; drop it on every other channel.
    """

    url: Optional[object] = None
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the address a url button
    opens (WhatsApp up to 2,000 characters with 1 variable at the end; Viber 1,000).
    Open the page; required for url.
    """


class DefinitionStlMessageCardLayout(BaseModel):
    """Aliases: Card layout.

    Group: Rich card. Usage: Map it to the RCS standalone card's orientation and media height. Arrange the card; drop it on every other channel.
    """

    media_height: Optional[Literal["short", "medium", "tall"]] = FieldInfo(alias="mediaHeight", default=None)
    """Aliases: Media height.

    Group: Rich card. Usage: Map it to the RCS media height (short 112, medium 168,
    tall 264 DP). Size the card's media; drop it elsewhere.
    """

    orientation: Optional[Literal["vertical", "horizontal"]] = None
    """Aliases: Card orientation.

    Group: Rich card. Usage: Map it to the RCS card orientation. Put the media above
    or beside the text; drop it elsewhere.
    """


class DefinitionStlMessageCardMedia(BaseModel):
    type: Literal["image", "video", "audio", "document", "animation", "sticker", "voice", "videoNote", "livePhoto"]
    """
    Aliases: Picture, Photos (image); File (document); GIF (animation); Voice note
    (voice). Group: Media attachments. Usage: Read it to pick the channel's media
    kind. Show the file the right way; where a channel lacks the kind, fall back
    (voice and videoNote to audio and video, livePhoto to image, animation to video)
    or drop the item.
    """

    url: Union[str, object]
    """Aliases: Media URL.

    Group: Media attachments. Usage: Read it to fetch or upload the file for the
    channel. Point to the file; never remove it. May be a variable alone ({{name}})
    or contain variables, filled per send, so an approved template can send a
    different file each time.
    """

    thumbnail: Optional[str] = None
    """Aliases: Thumbnail.

    Group: Media attachments. Usage: Map it to the RCS thumbnail or the Viber video
    thumbnail. Show a preview while the file loads; drop it where a channel makes
    its own.
    """


class DefinitionStlMessageCard(BaseModel):
    body: Optional[str] = None
    """Aliases: Card body.

    Group: Rich card. Usage: Map it to the card text (RCS description 2,000;
    WhatsApp card body 160; Viber content 1,000, 200 recommended). Describe the
    card; shorten it to the channel's limit.
    """

    buttons: Optional[List[DefinitionStlMessageCardButton]] = None
    """Aliases: Card buttons, Card suggestions.

    Group: Rich card. Usage: Map each item to a card button (RCS up to 4, WhatsApp
    carousel up to 2). Let the recipient act on this card; past the limit, drop the
    last items.
    """

    layout: Optional[DefinitionStlMessageCardLayout] = None
    """Aliases: Card layout.

    Group: Rich card. Usage: Map it to the RCS standalone card's orientation and
    media height. Arrange the card; drop it on every other channel.
    """

    media: Optional[DefinitionStlMessageCardMedia] = None

    title: Optional[str] = None
    """Aliases: Title, Card title.

    Group: Rich card. Usage: Map it to the card title (RCS 200 characters; Viber
    38). Name the card; a good candidate to fold into the card text where a channel
    has no card title (WhatsApp).
    """


class DefinitionStlMessageCarouselCardButtonEvent(BaseModel):
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS create-calendar-event action adds. Save the event to the recipient's calendar; required for calendar.
    """

    end: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's end time.
    Place the event in the calendar; never remove it.
    """

    start: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's start time.
    Place the event in the calendar; never remove it.
    """

    title: str
    """Aliases: Event title.

    Group: Buttons and suggested replies. Usage: Map it to the event title (RCS up
    to 100 characters). Name the event; never remove it.
    """

    body: Optional[str] = None
    """Aliases: Event description.

    Group: Buttons and suggested replies. Usage: Map it to the event description
    (RCS up to 500 characters). Describe the event; a good candidate to remove when
    space is short.
    """


class DefinitionStlMessageCarouselCardButtonLocation(BaseModel):
    latitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's latitude. Place the
    pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    longitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's longitude. Place
    the pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    address: Optional[str] = None
    """Aliases: Venue address.

    Group: Location and contact. Usage: Map it to the place's address (a Telegram
    venue's address). Describe where the place is; drop it where a channel shows the
    pin only.
    """

    name: Optional[str] = None
    """Aliases: Place name, Venue title.

    Group: Location and contact. Usage: Map it to the place's name (a Telegram
    venue's title). Name the place; drop it where a channel shows the pin only.
    """


class DefinitionStlMessageCarouselCardButton(BaseModel):
    label: str
    """Aliases: Button label.

    Group: Buttons and suggested replies. Usage: Map it to the button's text. Name
    the action; never remove it, and shorten it to the channel's limit (25 on
    WhatsApp and RCS, 30 on Viber).
    """

    type: Literal["reply", "url", "call", "copyCode", "shareLocation", "viewLocation", "calendar", "flow"]
    """
    Aliases: Quick reply, Suggested reply, Callback (reply); URL button, Open URL,
    Mini App, Web app (url); Phone number, Dial (call); Copy code, Copy-text, Coupon
    code (copyCode); Share location, Request location (shareLocation); View location
    (viewLocation); Create calendar event (calendar); WhatsApp Flow (flow). Group:
    Buttons and suggested replies. Usage: Read it to pick the channel's button kind.
    Do the right thing on tap; drop the button where a channel lacks the kind.
    """

    code: Optional[str] = None
    """Aliases: Code.

    Group: Buttons and suggested replies. Usage: Map it to the code a copyCode
    button copies (WhatsApp up to 20 characters). Put the code on the clipboard;
    required for copyCode.
    """

    event: Optional[DefinitionStlMessageCarouselCardButtonEvent] = None
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS
    create-calendar-event action adds. Save the event to the recipient's calendar;
    required for calendar.
    """

    flow_id: Optional[str] = FieldInfo(alias="flowId", default=None)
    """Aliases: Flow ID.

    Group: Buttons and suggested replies. Usage: Map it to the flow_id of a WhatsApp
    FLOW button: the id WhatsApp Manager shows for a Flow published on the WhatsApp
    account that sends the template. Open the Flow; required for flow. Only WhatsApp
    shows a flow button; drop it on every other channel.
    """

    location: Optional[DefinitionStlMessageCarouselCardButtonLocation] = None

    open: Optional[Literal["browser", "webview"]] = None
    """Aliases: Webview (webview).

    Group: Buttons and suggested replies. Usage: Map it to the RCS browser or
    webview choice, or a Telegram Mini App for webview. Open the page in a browser
    or inside the chat; where a channel opens a browser only, a good candidate to
    remove.
    """

    payload: Optional[str] = None
    """Aliases: Postback data, Callback data.

    Group: Buttons and suggested replies. Usage: Send it back when a reply button is
    tapped (RCS up to 2,048 characters; Telegram 1–64 bytes). Tell the replies
    apart; where a channel sends back the label only, a good candidate to remove.
    """

    phone: Optional[str] = None
    """Aliases: Number.

    Group: Buttons and suggested replies. Usage: Map it to the number a call button
    dials (WhatsApp 20 characters). Start a phone call; required for call.
    """

    size: Optional[Literal["full", "half", "tall"]] = None
    """Aliases: Webview mode.

    Group: Buttons and suggested replies. Usage: Map it to the RCS webview mode.
    Size the in-chat page; drop it on every other channel.
    """

    url: Optional[object] = None
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the address a url button
    opens (WhatsApp up to 2,000 characters with 1 variable at the end; Viber 1,000).
    Open the page; required for url.
    """


class DefinitionStlMessageCarouselCardMedia(BaseModel):
    type: Literal["image", "video", "audio", "document", "animation", "sticker", "voice", "videoNote", "livePhoto"]
    """
    Aliases: Picture, Photos (image); File (document); GIF (animation); Voice note
    (voice). Group: Media attachments. Usage: Read it to pick the channel's media
    kind. Show the file the right way; where a channel lacks the kind, fall back
    (voice and videoNote to audio and video, livePhoto to image, animation to video)
    or drop the item.
    """

    url: Union[str, object]
    """Aliases: Media URL.

    Group: Media attachments. Usage: Read it to fetch or upload the file for the
    channel. Point to the file; never remove it. May be a variable alone ({{name}})
    or contain variables, filled per send, so an approved template can send a
    different file each time.
    """

    thumbnail: Optional[str] = None
    """Aliases: Thumbnail.

    Group: Media attachments. Usage: Map it to the RCS thumbnail or the Viber video
    thumbnail. Show a preview while the file loads; drop it where a channel makes
    its own.
    """


class DefinitionStlMessageCarouselCard(BaseModel):
    body: Optional[str] = None
    """Aliases: Card body.

    Group: Rich card. Usage: Map it to the card text (RCS description 2,000;
    WhatsApp card body 160; Viber content 1,000, 200 recommended). Describe the
    card; shorten it to the channel's limit.
    """

    buttons: Optional[List[DefinitionStlMessageCarouselCardButton]] = None
    """Aliases: Card buttons, Card suggestions.

    Group: Rich card. Usage: Map each item to a card button (RCS up to 4, WhatsApp
    carousel up to 2). Let the recipient act on this card; past the limit, drop the
    last items.
    """

    media: Optional[DefinitionStlMessageCarouselCardMedia] = None

    title: Optional[str] = None
    """Aliases: Title, Card title.

    Group: Rich card. Usage: Map it to the card title (RCS 200 characters; Viber
    38). Name the card; a good candidate to fold into the card text where a channel
    has no card title (WhatsApp).
    """


class DefinitionStlMessageCarousel(BaseModel):
    """Aliases: Carousel, Media card carousel, Rich media, Slideshow.

    Group: Carousel. Usage: Map it to the WhatsApp media card carousel, the RCS carousel, the Viber carousel or a Telegram media group or slideshow. Show several cards to swipe through; where a channel has no carousel, a good candidate to cut to its first card or to turn into a list.
    """

    cards: List[DefinitionStlMessageCarouselCard]
    """Aliases: Cards.

    Group: Carousel. Usage: Map each item to one carousel card, in order. Show one
    swipeable card per item; past a channel's count (Viber 2–5), drop the last
    cards.
    """

    width: Optional[Literal["small", "medium"]] = None
    """Aliases: Card width.

    Group: Carousel. Usage: Map it to the RCS carousel card width (small 180 DP,
    medium 296 DP). Size the cards; drop it on every other channel.
    """


class DefinitionStlMessageContact(BaseModel):
    name: str
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the contact card's name. Name the
    contact; never remove it.
    """

    phone: Optional[str] = None
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the contact card's phone number.
    Let the recipient save or call the number; keep it where the channel's card
    takes one.
    """


class DefinitionStlMessageLink(BaseModel):
    """Aliases: Link preview, Rich link, URL message.

    Group: Other message types. Usage: Map it to an RCS link preview, an Apple rich link or a Viber URL message. Show a web page as a tappable preview; elsewhere a good candidate to simplify into the URL in the body.
    """

    url: str
    """Aliases: none.

    Group: Other message types. Usage: Map it to the previewed page's address. Open
    the page; never remove it.
    """


class DefinitionStlMessageListSectionItem(BaseModel):
    id: str
    """Aliases: none.

    Group: Lists and pickers. Usage: Send it back as the answer when the option is
    picked. Keep it on every channel that has lists.
    """

    title: str
    """Aliases: Item title.

    Group: Lists and pickers. Usage: Map it to the option's text. Name the option;
    never remove it.
    """

    image: Optional[str] = None
    """Aliases: Item image.

    Group: Lists and pickers. Usage: Map it to the Apple list picker item image
    (60×60 pt, 180 px @3x). Show a picture beside the option; drop it on Viber.
    """

    subtitle: Optional[str] = None
    """Aliases: Item subtitle.

    Group: Lists and pickers. Usage: Map it to the WhatsApp list row description (72
    characters) or the Apple list picker item subtitle. Add a second line to the
    option; drop it on Viber.
    """


class DefinitionStlMessageListSection(BaseModel):
    items: List[DefinitionStlMessageListSectionItem]
    """Aliases: Selectable replies, Items.

    Group: Lists and pickers. Usage: Map each item to one list option. Show the
    options to pick from; past a channel's count (Viber 2–5), drop the last items.
    """

    multiple: Optional[bool] = None
    """Aliases: Multi-select.

    Group: Lists and pickers. Usage: Map it to the Apple per-section multi-select
    flag. Let the recipient pick more than one option; where a channel allows one
    pick only, a good candidate to remove.
    """

    title: Optional[str] = None
    """Aliases: Section title.

    Group: Lists and pickers. Usage: Map it to the Apple list picker section title.
    Name a group of options; drop it where a channel has no sections.
    """


class DefinitionStlMessageList(BaseModel):
    """Aliases: List message, List picker.

    Group: Lists and pickers. Usage: Map it to the Viber list message or the Apple list picker; the body is the list's prompt. Let the recipient pick from a menu; elsewhere a good candidate to simplify into reply buttons or numbered lines in the body.
    """

    sections: List[DefinitionStlMessageListSection]
    """Aliases: Sections.

    Group: Lists and pickers. Usage: Map each item to an Apple list picker section;
    Viber takes one section. Group the options; merge them into one section where a
    channel has no sections.
    """


class DefinitionStlMessageLocation(BaseModel):
    latitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's latitude. Place the
    pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    longitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's longitude. Place
    the pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    address: Optional[str] = None
    """Aliases: Venue address.

    Group: Location and contact. Usage: Map it to the place's address (a Telegram
    venue's address). Describe where the place is; drop it where a channel shows the
    pin only.
    """

    name: Optional[str] = None
    """Aliases: Place name, Venue title.

    Group: Location and contact. Usage: Map it to the place's name (a Telegram
    venue's title). Name the place; drop it where a channel shows the pin only.
    """


class DefinitionStlMessageMedia(BaseModel):
    type: Literal["image", "video", "audio", "document", "animation", "sticker", "voice", "videoNote", "livePhoto"]
    """
    Aliases: Picture, Photos (image); File (document); GIF (animation); Voice note
    (voice). Group: Media attachments. Usage: Read it to pick the channel's media
    kind. Show the file the right way; where a channel lacks the kind, fall back
    (voice and videoNote to audio and video, livePhoto to image, animation to video)
    or drop the item.
    """

    url: Union[str, object]
    """Aliases: Media URL.

    Group: Media attachments. Usage: Read it to fetch or upload the file for the
    channel. Point to the file; never remove it. May be a variable alone ({{name}})
    or contain variables, filled per send, so an approved template can send a
    different file each time.
    """

    thumbnail: Optional[str] = None
    """Aliases: Thumbnail.

    Group: Media attachments. Usage: Map it to the RCS thumbnail or the Viber video
    thumbnail. Show a preview while the file loads; drop it where a channel makes
    its own.
    """


class DefinitionStlMessageOffer(BaseModel):
    """Aliases: Limited-time offer.

    Group: Commerce and offers. Usage: Map it to the WhatsApp limited-time offer's expiry date and countdown timer; elsewhere write the expiry as a date in the body. Show how long an offer lasts; elsewhere a good candidate to simplify into a date in the body.
    """

    countdown: Optional[bool] = None
    """Aliases: Countdown timer.

    Group: Commerce and offers. Usage: Map it to the offer's countdown timer
    (WhatsApp's has_expiration). Show the time left; false shows no expiry, and an
    offer without a countdown may leave out expiry.
    """

    expiry: Union[str, object, None] = None
    """Aliases: Expiry date.

    Group: Commerce and offers. Usage: Map it to the offer's expiry date. Say when
    the offer ends. May be a variable ({{name}}) filled with an ISO 8601 date-time
    per send. Required unless countdown is false.
    """


class DefinitionStlMessageTemplateVariables(BaseModel):
    example: str
    """Aliases: Sample value.

    Group: Approved templates and free-form messages. Usage: Send it as the
    variable's sample for template review, and show it in previews. Not needed on
    free-form channels.
    """

    default: Optional[str] = None
    """Aliases: Fallback value, Saved value.

    Group: Approved templates and free-form messages. Usage: Fill the variable with
    it when a send gives no value, so the variable is optional; a send that gives
    one overrides it. Leave it out to make every send give a value.
    """

    pattern: Optional[str] = None
    """Aliases: Format, Validation, Regex.

    Group: Approved templates and free-form messages. Usage: Refuse a send whose
    value for the variable does not match this regular expression, which is not
    anchored: write ^ and $ to match the whole value. The example and the default
    must match it. Only for a variable standing for text; a file's address, a
    coordinate or a date-time has its own format.
    """


class DefinitionStlMessageTemplate(BaseModel):
    """Aliases: Message template, Templates.

    Group: Approved templates and free-form messages. Usage: Map it to the channel's template object where one exists (WhatsApp; Viber in Russia, Ukraine and Belarus) to submit for approval; free-form channels read only its variables. Leave it out for a free-form message.
    """

    category: Optional[Literal["marketing", "utility", "authentication"]] = None
    """Aliases: Template category.

    Group: Approved templates and free-form messages. Usage: Map it to the template
    category for review, and check category-only features against it (a carousel is
    marketing only; a location header is utility and marketing only). Drop it on
    free-form channels.
    """

    name: Optional[str] = None
    """Aliases: Template name.

    Group: Approved templates and free-form messages. Usage: Map it to the template
    name when submitting for approval. Not used on free-form channels; drop it
    there.
    """

    variables: Optional[Dict[str, DefinitionStlMessageTemplateVariables]] = None
    """Aliases: Variables.

    Group: Approved templates and free-form messages. Usage: Read it to find each
    {{name}} in the text and its example value; send the examples for template
    review and fill the real values at send time. Keep it on every channel that
    sends personalized text.
    """


class DefinitionStlMessage(BaseModel):
    """One message written in STL.

    Shared properties work on every channel that has the feature; x_<channel> blocks hold features only one channel has. Channel limits live in the descriptions, not in the shared properties, because they differ per channel. Extension blocks do encode their channel's limits.
    """

    body: str
    """Aliases: Body, SMS body, Text, Caption, Content, Description, Prompt, Paragraph.

    Group: Text and length limits. Usage: Map it to the channel's main text field
    (body, text, caption, card description or list prompt). Show the main message
    text; every channel supports it, so never remove it.
    """

    stl_version: Literal["1.0"] = FieldInfo(alias="stlVersion")
    """Aliases: none.

    Group: none (document). Usage: Read it first to choose the parsing rules for the
    rest of the message. Never remove it.
    """

    auth: Optional[DefinitionStlMessageAuth] = None
    """Aliases: Authentication template.

    Group: Payments and authentication. Usage: Map it to the WhatsApp authentication
    template or an RCS one-time code read by the SMS Retriever API. Give the
    recipient a one-time code; where a channel has no code feature, a good candidate
    to fall back to a code in the body.
    """

    buttons: Optional[List[DefinitionStlMessageButton]] = None
    """Aliases: Buttons, Suggestions, Suggested actions, Keyboards, CTA.

    Group: Buttons and suggested replies. Usage: Map each item to the channel's
    buttons, suggestions, keyboard or quick replies. Let the recipient reply or act
    in one tap; past a channel's limit, drop the last items first. Where a channel
    lacks a type, put its link, number or code in the body, or drop it.
    """

    card: Optional[DefinitionStlMessageCard] = None

    carousel: Optional[DefinitionStlMessageCarousel] = None
    """Aliases: Carousel, Media card carousel, Rich media, Slideshow.

    Group: Carousel. Usage: Map it to the WhatsApp media card carousel, the RCS
    carousel, the Viber carousel or a Telegram media group or slideshow. Show
    several cards to swipe through; where a channel has no carousel, a good
    candidate to cut to its first card or to turn into a list.
    """

    contact: Optional[DefinitionStlMessageContact] = None

    footer: Optional[str] = None
    """Aliases: Footer.

    Group: Footer. Usage: Map it to the WhatsApp footer. Show a short static note
    under the body; a good candidate for removal, or for folding into the body,
    elsewhere.
    """

    format: Optional[Literal["plain", "markdown"]] = None
    """Aliases: Formatting; Markdown (markdown).

    Group: Text formatting. Usage: Read it to turn STL marks in the text into the
    channel's markup. Where a channel has no formatting, strip the marks and keep
    the words; a good candidate to simplify to plain.
    """

    header: Optional[str] = None
    """Aliases: Header, Bubble title.

    Group: Header. Usage: Map it to the WhatsApp text header, the RCS card title, or
    the Apple bubble title (on a text message, its bold subject). Show a short title
    above the body; a good candidate to fold into the first line of the body where a
    channel has no header.
    """

    link: Optional[DefinitionStlMessageLink] = None
    """Aliases: Link preview, Rich link, URL message.

    Group: Other message types. Usage: Map it to an RCS link preview, an Apple rich
    link or a Viber URL message. Show a web page as a tappable preview; elsewhere a
    good candidate to simplify into the URL in the body.
    """

    list: Optional[DefinitionStlMessageList] = None
    """Aliases: List message, List picker.

    Group: Lists and pickers. Usage: Map it to the Viber list message or the Apple
    list picker; the body is the list's prompt. Let the recipient pick from a menu;
    elsewhere a good candidate to simplify into reply buttons or numbered lines in
    the body.
    """

    location: Optional[DefinitionStlMessageLocation] = None

    media: Optional[List[DefinitionStlMessageMedia]] = None
    """Aliases: Media, Attachments, Header media, Media group.

    Group: Media attachments. Usage: Map each item to the channel's media field
    (header media, attachment, picture, file, or a Telegram media group). Show files
    with the message; where a channel takes fewer items, send the rest as messages
    of their own or drop them.
    """

    offer: Optional[DefinitionStlMessageOffer] = None
    """Aliases: Limited-time offer.

    Group: Commerce and offers. Usage: Map it to the WhatsApp limited-time offer's
    expiry date and countdown timer; elsewhere write the expiry as a date in the
    body. Show how long an offer lasts; elsewhere a good candidate to simplify into
    a date in the body.
    """

    subject: Optional[str] = None
    """Aliases: Subject, MMS subject.

    Group: Header. Usage: Map it to the MMS subject line. Show a short line above
    the message where the channel has a subject; channels without one ignore it, so
    never fold it into the body.
    """

    template: Optional[DefinitionStlMessageTemplate] = None
    """Aliases: Message template, Templates.

    Group: Approved templates and free-form messages. Usage: Map it to the channel's
    template object where one exists (WhatsApp; Viber in Russia, Ukraine and
    Belarus) to submit for approval; free-form channels read only its variables.
    Leave it out for a free-form message.
    """


Definition: TypeAlias = Union[TemplateDefinition, DefinitionStlMessage, Optional[object], None]


class PendingChannelDefinitionsStlMessageAuthApp(BaseModel):
    package_name: str = FieldInfo(alias="packageName")
    """Aliases: Package name.

    Group: Payments and authentication. Usage: Map it to the Android package name of
    the app that fills in the code. Name the app; never remove it.
    """

    signature_hash: str = FieldInfo(alias="signatureHash")
    """Aliases: App signature hash.

    Group: Payments and authentication. Usage: Map it to the app's 11-character
    signing-key hash, the one Android's SMS Retriever uses. Prove the app is the one
    named; never remove it.
    """


class PendingChannelDefinitionsStlMessageAuth(BaseModel):
    """Aliases: Authentication template.

    Group: Payments and authentication. Usage: Map it to the WhatsApp authentication template or an RCS one-time code read by the SMS Retriever API. Give the recipient a one-time code; where a channel has no code feature, a good candidate to fall back to a code in the body.
    """

    code: str
    """Aliases: OTP code.

    Group: Payments and authentication. Usage: Map it to the one-time code (on
    WhatsApp, the only variable). Give the recipient the code; never remove it.
    """

    method: Literal["otp"]
    """Aliases: OTP (otp).

    Group: Payments and authentication. Usage: Read it to choose the kind of
    authentication; STL 1.0 has one-time codes only. Never remove it.
    """

    apps: Optional[List[PendingChannelDefinitionsStlMessageAuthApp]] = None
    """Aliases: Supported apps, Autofill apps.

    Group: Payments and authentication. Usage: Map it to WhatsApp's supported apps
    for a one-tap button. Needed for one-tap; other channels ignore it today.
    """

    delivery: Optional[Literal["copyCode", "oneTap"]] = None
    """Aliases: OTP button; Copy code (copyCode); One-tap (oneTap).

    Group: Payments and authentication. Usage: Map it to the WhatsApp authentication
    button type. Let the recipient copy or autofill the code in one tap; drop it on
    channels without code buttons.
    """

    expiry_minutes: Optional[int] = FieldInfo(alias="expiryMinutes", default=None)
    """Aliases: Code expiration, Expiry note.

    Group: Payments and authentication. Usage: Map it to the expiry footer WhatsApp
    adds ("This code expires in 10 minutes."). Say how long the code lasts; other
    channels ignore it, since their text is the body.
    """

    label: Optional[str] = None
    """Aliases: Button label.

    Group: Payments and authentication. Usage: Map it to the label of the code
    button. Name the action; channels that set their own label ignore it.
    """

    security_note: Optional[bool] = FieldInfo(alias="securityNote", default=None)
    """Aliases: Security recommendation.

    Group: Payments and authentication. Usage: Map it to the security line WhatsApp
    adds after the code ("For your security, do not share this code."). Warn the
    recipient not to share the code; other channels ignore it, since their text is
    the body.
    """


class PendingChannelDefinitionsStlMessageButtonEvent(BaseModel):
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS create-calendar-event action adds. Save the event to the recipient's calendar; required for calendar.
    """

    end: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's end time.
    Place the event in the calendar; never remove it.
    """

    start: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's start time.
    Place the event in the calendar; never remove it.
    """

    title: str
    """Aliases: Event title.

    Group: Buttons and suggested replies. Usage: Map it to the event title (RCS up
    to 100 characters). Name the event; never remove it.
    """

    body: Optional[str] = None
    """Aliases: Event description.

    Group: Buttons and suggested replies. Usage: Map it to the event description
    (RCS up to 500 characters). Describe the event; a good candidate to remove when
    space is short.
    """


class PendingChannelDefinitionsStlMessageButtonLocation(BaseModel):
    latitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's latitude. Place the
    pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    longitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's longitude. Place
    the pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    address: Optional[str] = None
    """Aliases: Venue address.

    Group: Location and contact. Usage: Map it to the place's address (a Telegram
    venue's address). Describe where the place is; drop it where a channel shows the
    pin only.
    """

    name: Optional[str] = None
    """Aliases: Place name, Venue title.

    Group: Location and contact. Usage: Map it to the place's name (a Telegram
    venue's title). Name the place; drop it where a channel shows the pin only.
    """


class PendingChannelDefinitionsStlMessageButton(BaseModel):
    label: str
    """Aliases: Button label.

    Group: Buttons and suggested replies. Usage: Map it to the button's text. Name
    the action; never remove it, and shorten it to the channel's limit (25 on
    WhatsApp and RCS, 30 on Viber).
    """

    type: Literal["reply", "url", "call", "copyCode", "shareLocation", "viewLocation", "calendar", "flow"]
    """
    Aliases: Quick reply, Suggested reply, Callback (reply); URL button, Open URL,
    Mini App, Web app (url); Phone number, Dial (call); Copy code, Copy-text, Coupon
    code (copyCode); Share location, Request location (shareLocation); View location
    (viewLocation); Create calendar event (calendar); WhatsApp Flow (flow). Group:
    Buttons and suggested replies. Usage: Read it to pick the channel's button kind.
    Do the right thing on tap; drop the button where a channel lacks the kind.
    """

    code: Optional[str] = None
    """Aliases: Code.

    Group: Buttons and suggested replies. Usage: Map it to the code a copyCode
    button copies (WhatsApp up to 20 characters). Put the code on the clipboard;
    required for copyCode.
    """

    event: Optional[PendingChannelDefinitionsStlMessageButtonEvent] = None
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS
    create-calendar-event action adds. Save the event to the recipient's calendar;
    required for calendar.
    """

    flow_id: Optional[str] = FieldInfo(alias="flowId", default=None)
    """Aliases: Flow ID.

    Group: Buttons and suggested replies. Usage: Map it to the flow_id of a WhatsApp
    FLOW button: the id WhatsApp Manager shows for a Flow published on the WhatsApp
    account that sends the template. Open the Flow; required for flow. Only WhatsApp
    shows a flow button; drop it on every other channel.
    """

    location: Optional[PendingChannelDefinitionsStlMessageButtonLocation] = None

    open: Optional[Literal["browser", "webview"]] = None
    """Aliases: Webview (webview).

    Group: Buttons and suggested replies. Usage: Map it to the RCS browser or
    webview choice, or a Telegram Mini App for webview. Open the page in a browser
    or inside the chat; where a channel opens a browser only, a good candidate to
    remove.
    """

    payload: Optional[str] = None
    """Aliases: Postback data, Callback data.

    Group: Buttons and suggested replies. Usage: Send it back when a reply button is
    tapped (RCS up to 2,048 characters; Telegram 1–64 bytes). Tell the replies
    apart; where a channel sends back the label only, a good candidate to remove.
    """

    phone: Optional[str] = None
    """Aliases: Number.

    Group: Buttons and suggested replies. Usage: Map it to the number a call button
    dials (WhatsApp 20 characters). Start a phone call; required for call.
    """

    size: Optional[Literal["full", "half", "tall"]] = None
    """Aliases: Webview mode.

    Group: Buttons and suggested replies. Usage: Map it to the RCS webview mode.
    Size the in-chat page; drop it on every other channel.
    """

    url: Optional[object] = None
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the address a url button
    opens (WhatsApp up to 2,000 characters with 1 variable at the end; Viber 1,000).
    Open the page; required for url.
    """


class PendingChannelDefinitionsStlMessageCardButtonEvent(BaseModel):
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS create-calendar-event action adds. Save the event to the recipient's calendar; required for calendar.
    """

    end: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's end time.
    Place the event in the calendar; never remove it.
    """

    start: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's start time.
    Place the event in the calendar; never remove it.
    """

    title: str
    """Aliases: Event title.

    Group: Buttons and suggested replies. Usage: Map it to the event title (RCS up
    to 100 characters). Name the event; never remove it.
    """

    body: Optional[str] = None
    """Aliases: Event description.

    Group: Buttons and suggested replies. Usage: Map it to the event description
    (RCS up to 500 characters). Describe the event; a good candidate to remove when
    space is short.
    """


class PendingChannelDefinitionsStlMessageCardButtonLocation(BaseModel):
    latitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's latitude. Place the
    pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    longitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's longitude. Place
    the pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    address: Optional[str] = None
    """Aliases: Venue address.

    Group: Location and contact. Usage: Map it to the place's address (a Telegram
    venue's address). Describe where the place is; drop it where a channel shows the
    pin only.
    """

    name: Optional[str] = None
    """Aliases: Place name, Venue title.

    Group: Location and contact. Usage: Map it to the place's name (a Telegram
    venue's title). Name the place; drop it where a channel shows the pin only.
    """


class PendingChannelDefinitionsStlMessageCardButton(BaseModel):
    label: str
    """Aliases: Button label.

    Group: Buttons and suggested replies. Usage: Map it to the button's text. Name
    the action; never remove it, and shorten it to the channel's limit (25 on
    WhatsApp and RCS, 30 on Viber).
    """

    type: Literal["reply", "url", "call", "copyCode", "shareLocation", "viewLocation", "calendar", "flow"]
    """
    Aliases: Quick reply, Suggested reply, Callback (reply); URL button, Open URL,
    Mini App, Web app (url); Phone number, Dial (call); Copy code, Copy-text, Coupon
    code (copyCode); Share location, Request location (shareLocation); View location
    (viewLocation); Create calendar event (calendar); WhatsApp Flow (flow). Group:
    Buttons and suggested replies. Usage: Read it to pick the channel's button kind.
    Do the right thing on tap; drop the button where a channel lacks the kind.
    """

    code: Optional[str] = None
    """Aliases: Code.

    Group: Buttons and suggested replies. Usage: Map it to the code a copyCode
    button copies (WhatsApp up to 20 characters). Put the code on the clipboard;
    required for copyCode.
    """

    event: Optional[PendingChannelDefinitionsStlMessageCardButtonEvent] = None
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS
    create-calendar-event action adds. Save the event to the recipient's calendar;
    required for calendar.
    """

    flow_id: Optional[str] = FieldInfo(alias="flowId", default=None)
    """Aliases: Flow ID.

    Group: Buttons and suggested replies. Usage: Map it to the flow_id of a WhatsApp
    FLOW button: the id WhatsApp Manager shows for a Flow published on the WhatsApp
    account that sends the template. Open the Flow; required for flow. Only WhatsApp
    shows a flow button; drop it on every other channel.
    """

    location: Optional[PendingChannelDefinitionsStlMessageCardButtonLocation] = None

    open: Optional[Literal["browser", "webview"]] = None
    """Aliases: Webview (webview).

    Group: Buttons and suggested replies. Usage: Map it to the RCS browser or
    webview choice, or a Telegram Mini App for webview. Open the page in a browser
    or inside the chat; where a channel opens a browser only, a good candidate to
    remove.
    """

    payload: Optional[str] = None
    """Aliases: Postback data, Callback data.

    Group: Buttons and suggested replies. Usage: Send it back when a reply button is
    tapped (RCS up to 2,048 characters; Telegram 1–64 bytes). Tell the replies
    apart; where a channel sends back the label only, a good candidate to remove.
    """

    phone: Optional[str] = None
    """Aliases: Number.

    Group: Buttons and suggested replies. Usage: Map it to the number a call button
    dials (WhatsApp 20 characters). Start a phone call; required for call.
    """

    size: Optional[Literal["full", "half", "tall"]] = None
    """Aliases: Webview mode.

    Group: Buttons and suggested replies. Usage: Map it to the RCS webview mode.
    Size the in-chat page; drop it on every other channel.
    """

    url: Optional[object] = None
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the address a url button
    opens (WhatsApp up to 2,000 characters with 1 variable at the end; Viber 1,000).
    Open the page; required for url.
    """


class PendingChannelDefinitionsStlMessageCardLayout(BaseModel):
    """Aliases: Card layout.

    Group: Rich card. Usage: Map it to the RCS standalone card's orientation and media height. Arrange the card; drop it on every other channel.
    """

    media_height: Optional[Literal["short", "medium", "tall"]] = FieldInfo(alias="mediaHeight", default=None)
    """Aliases: Media height.

    Group: Rich card. Usage: Map it to the RCS media height (short 112, medium 168,
    tall 264 DP). Size the card's media; drop it elsewhere.
    """

    orientation: Optional[Literal["vertical", "horizontal"]] = None
    """Aliases: Card orientation.

    Group: Rich card. Usage: Map it to the RCS card orientation. Put the media above
    or beside the text; drop it elsewhere.
    """


class PendingChannelDefinitionsStlMessageCardMedia(BaseModel):
    type: Literal["image", "video", "audio", "document", "animation", "sticker", "voice", "videoNote", "livePhoto"]
    """
    Aliases: Picture, Photos (image); File (document); GIF (animation); Voice note
    (voice). Group: Media attachments. Usage: Read it to pick the channel's media
    kind. Show the file the right way; where a channel lacks the kind, fall back
    (voice and videoNote to audio and video, livePhoto to image, animation to video)
    or drop the item.
    """

    url: Union[str, object]
    """Aliases: Media URL.

    Group: Media attachments. Usage: Read it to fetch or upload the file for the
    channel. Point to the file; never remove it. May be a variable alone ({{name}})
    or contain variables, filled per send, so an approved template can send a
    different file each time.
    """

    thumbnail: Optional[str] = None
    """Aliases: Thumbnail.

    Group: Media attachments. Usage: Map it to the RCS thumbnail or the Viber video
    thumbnail. Show a preview while the file loads; drop it where a channel makes
    its own.
    """


class PendingChannelDefinitionsStlMessageCard(BaseModel):
    body: Optional[str] = None
    """Aliases: Card body.

    Group: Rich card. Usage: Map it to the card text (RCS description 2,000;
    WhatsApp card body 160; Viber content 1,000, 200 recommended). Describe the
    card; shorten it to the channel's limit.
    """

    buttons: Optional[List[PendingChannelDefinitionsStlMessageCardButton]] = None
    """Aliases: Card buttons, Card suggestions.

    Group: Rich card. Usage: Map each item to a card button (RCS up to 4, WhatsApp
    carousel up to 2). Let the recipient act on this card; past the limit, drop the
    last items.
    """

    layout: Optional[PendingChannelDefinitionsStlMessageCardLayout] = None
    """Aliases: Card layout.

    Group: Rich card. Usage: Map it to the RCS standalone card's orientation and
    media height. Arrange the card; drop it on every other channel.
    """

    media: Optional[PendingChannelDefinitionsStlMessageCardMedia] = None

    title: Optional[str] = None
    """Aliases: Title, Card title.

    Group: Rich card. Usage: Map it to the card title (RCS 200 characters; Viber
    38). Name the card; a good candidate to fold into the card text where a channel
    has no card title (WhatsApp).
    """


class PendingChannelDefinitionsStlMessageCarouselCardButtonEvent(BaseModel):
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS create-calendar-event action adds. Save the event to the recipient's calendar; required for calendar.
    """

    end: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's end time.
    Place the event in the calendar; never remove it.
    """

    start: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's start time.
    Place the event in the calendar; never remove it.
    """

    title: str
    """Aliases: Event title.

    Group: Buttons and suggested replies. Usage: Map it to the event title (RCS up
    to 100 characters). Name the event; never remove it.
    """

    body: Optional[str] = None
    """Aliases: Event description.

    Group: Buttons and suggested replies. Usage: Map it to the event description
    (RCS up to 500 characters). Describe the event; a good candidate to remove when
    space is short.
    """


class PendingChannelDefinitionsStlMessageCarouselCardButtonLocation(BaseModel):
    latitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's latitude. Place the
    pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    longitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's longitude. Place
    the pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    address: Optional[str] = None
    """Aliases: Venue address.

    Group: Location and contact. Usage: Map it to the place's address (a Telegram
    venue's address). Describe where the place is; drop it where a channel shows the
    pin only.
    """

    name: Optional[str] = None
    """Aliases: Place name, Venue title.

    Group: Location and contact. Usage: Map it to the place's name (a Telegram
    venue's title). Name the place; drop it where a channel shows the pin only.
    """


class PendingChannelDefinitionsStlMessageCarouselCardButton(BaseModel):
    label: str
    """Aliases: Button label.

    Group: Buttons and suggested replies. Usage: Map it to the button's text. Name
    the action; never remove it, and shorten it to the channel's limit (25 on
    WhatsApp and RCS, 30 on Viber).
    """

    type: Literal["reply", "url", "call", "copyCode", "shareLocation", "viewLocation", "calendar", "flow"]
    """
    Aliases: Quick reply, Suggested reply, Callback (reply); URL button, Open URL,
    Mini App, Web app (url); Phone number, Dial (call); Copy code, Copy-text, Coupon
    code (copyCode); Share location, Request location (shareLocation); View location
    (viewLocation); Create calendar event (calendar); WhatsApp Flow (flow). Group:
    Buttons and suggested replies. Usage: Read it to pick the channel's button kind.
    Do the right thing on tap; drop the button where a channel lacks the kind.
    """

    code: Optional[str] = None
    """Aliases: Code.

    Group: Buttons and suggested replies. Usage: Map it to the code a copyCode
    button copies (WhatsApp up to 20 characters). Put the code on the clipboard;
    required for copyCode.
    """

    event: Optional[PendingChannelDefinitionsStlMessageCarouselCardButtonEvent] = None
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS
    create-calendar-event action adds. Save the event to the recipient's calendar;
    required for calendar.
    """

    flow_id: Optional[str] = FieldInfo(alias="flowId", default=None)
    """Aliases: Flow ID.

    Group: Buttons and suggested replies. Usage: Map it to the flow_id of a WhatsApp
    FLOW button: the id WhatsApp Manager shows for a Flow published on the WhatsApp
    account that sends the template. Open the Flow; required for flow. Only WhatsApp
    shows a flow button; drop it on every other channel.
    """

    location: Optional[PendingChannelDefinitionsStlMessageCarouselCardButtonLocation] = None

    open: Optional[Literal["browser", "webview"]] = None
    """Aliases: Webview (webview).

    Group: Buttons and suggested replies. Usage: Map it to the RCS browser or
    webview choice, or a Telegram Mini App for webview. Open the page in a browser
    or inside the chat; where a channel opens a browser only, a good candidate to
    remove.
    """

    payload: Optional[str] = None
    """Aliases: Postback data, Callback data.

    Group: Buttons and suggested replies. Usage: Send it back when a reply button is
    tapped (RCS up to 2,048 characters; Telegram 1–64 bytes). Tell the replies
    apart; where a channel sends back the label only, a good candidate to remove.
    """

    phone: Optional[str] = None
    """Aliases: Number.

    Group: Buttons and suggested replies. Usage: Map it to the number a call button
    dials (WhatsApp 20 characters). Start a phone call; required for call.
    """

    size: Optional[Literal["full", "half", "tall"]] = None
    """Aliases: Webview mode.

    Group: Buttons and suggested replies. Usage: Map it to the RCS webview mode.
    Size the in-chat page; drop it on every other channel.
    """

    url: Optional[object] = None
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the address a url button
    opens (WhatsApp up to 2,000 characters with 1 variable at the end; Viber 1,000).
    Open the page; required for url.
    """


class PendingChannelDefinitionsStlMessageCarouselCardMedia(BaseModel):
    type: Literal["image", "video", "audio", "document", "animation", "sticker", "voice", "videoNote", "livePhoto"]
    """
    Aliases: Picture, Photos (image); File (document); GIF (animation); Voice note
    (voice). Group: Media attachments. Usage: Read it to pick the channel's media
    kind. Show the file the right way; where a channel lacks the kind, fall back
    (voice and videoNote to audio and video, livePhoto to image, animation to video)
    or drop the item.
    """

    url: Union[str, object]
    """Aliases: Media URL.

    Group: Media attachments. Usage: Read it to fetch or upload the file for the
    channel. Point to the file; never remove it. May be a variable alone ({{name}})
    or contain variables, filled per send, so an approved template can send a
    different file each time.
    """

    thumbnail: Optional[str] = None
    """Aliases: Thumbnail.

    Group: Media attachments. Usage: Map it to the RCS thumbnail or the Viber video
    thumbnail. Show a preview while the file loads; drop it where a channel makes
    its own.
    """


class PendingChannelDefinitionsStlMessageCarouselCard(BaseModel):
    body: Optional[str] = None
    """Aliases: Card body.

    Group: Rich card. Usage: Map it to the card text (RCS description 2,000;
    WhatsApp card body 160; Viber content 1,000, 200 recommended). Describe the
    card; shorten it to the channel's limit.
    """

    buttons: Optional[List[PendingChannelDefinitionsStlMessageCarouselCardButton]] = None
    """Aliases: Card buttons, Card suggestions.

    Group: Rich card. Usage: Map each item to a card button (RCS up to 4, WhatsApp
    carousel up to 2). Let the recipient act on this card; past the limit, drop the
    last items.
    """

    media: Optional[PendingChannelDefinitionsStlMessageCarouselCardMedia] = None

    title: Optional[str] = None
    """Aliases: Title, Card title.

    Group: Rich card. Usage: Map it to the card title (RCS 200 characters; Viber
    38). Name the card; a good candidate to fold into the card text where a channel
    has no card title (WhatsApp).
    """


class PendingChannelDefinitionsStlMessageCarousel(BaseModel):
    """Aliases: Carousel, Media card carousel, Rich media, Slideshow.

    Group: Carousel. Usage: Map it to the WhatsApp media card carousel, the RCS carousel, the Viber carousel or a Telegram media group or slideshow. Show several cards to swipe through; where a channel has no carousel, a good candidate to cut to its first card or to turn into a list.
    """

    cards: List[PendingChannelDefinitionsStlMessageCarouselCard]
    """Aliases: Cards.

    Group: Carousel. Usage: Map each item to one carousel card, in order. Show one
    swipeable card per item; past a channel's count (Viber 2–5), drop the last
    cards.
    """

    width: Optional[Literal["small", "medium"]] = None
    """Aliases: Card width.

    Group: Carousel. Usage: Map it to the RCS carousel card width (small 180 DP,
    medium 296 DP). Size the cards; drop it on every other channel.
    """


class PendingChannelDefinitionsStlMessageContact(BaseModel):
    name: str
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the contact card's name. Name the
    contact; never remove it.
    """

    phone: Optional[str] = None
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the contact card's phone number.
    Let the recipient save or call the number; keep it where the channel's card
    takes one.
    """


class PendingChannelDefinitionsStlMessageLink(BaseModel):
    """Aliases: Link preview, Rich link, URL message.

    Group: Other message types. Usage: Map it to an RCS link preview, an Apple rich link or a Viber URL message. Show a web page as a tappable preview; elsewhere a good candidate to simplify into the URL in the body.
    """

    url: str
    """Aliases: none.

    Group: Other message types. Usage: Map it to the previewed page's address. Open
    the page; never remove it.
    """


class PendingChannelDefinitionsStlMessageListSectionItem(BaseModel):
    id: str
    """Aliases: none.

    Group: Lists and pickers. Usage: Send it back as the answer when the option is
    picked. Keep it on every channel that has lists.
    """

    title: str
    """Aliases: Item title.

    Group: Lists and pickers. Usage: Map it to the option's text. Name the option;
    never remove it.
    """

    image: Optional[str] = None
    """Aliases: Item image.

    Group: Lists and pickers. Usage: Map it to the Apple list picker item image
    (60×60 pt, 180 px @3x). Show a picture beside the option; drop it on Viber.
    """

    subtitle: Optional[str] = None
    """Aliases: Item subtitle.

    Group: Lists and pickers. Usage: Map it to the WhatsApp list row description (72
    characters) or the Apple list picker item subtitle. Add a second line to the
    option; drop it on Viber.
    """


class PendingChannelDefinitionsStlMessageListSection(BaseModel):
    items: List[PendingChannelDefinitionsStlMessageListSectionItem]
    """Aliases: Selectable replies, Items.

    Group: Lists and pickers. Usage: Map each item to one list option. Show the
    options to pick from; past a channel's count (Viber 2–5), drop the last items.
    """

    multiple: Optional[bool] = None
    """Aliases: Multi-select.

    Group: Lists and pickers. Usage: Map it to the Apple per-section multi-select
    flag. Let the recipient pick more than one option; where a channel allows one
    pick only, a good candidate to remove.
    """

    title: Optional[str] = None
    """Aliases: Section title.

    Group: Lists and pickers. Usage: Map it to the Apple list picker section title.
    Name a group of options; drop it where a channel has no sections.
    """


class PendingChannelDefinitionsStlMessageList(BaseModel):
    """Aliases: List message, List picker.

    Group: Lists and pickers. Usage: Map it to the Viber list message or the Apple list picker; the body is the list's prompt. Let the recipient pick from a menu; elsewhere a good candidate to simplify into reply buttons or numbered lines in the body.
    """

    sections: List[PendingChannelDefinitionsStlMessageListSection]
    """Aliases: Sections.

    Group: Lists and pickers. Usage: Map each item to an Apple list picker section;
    Viber takes one section. Group the options; merge them into one section where a
    channel has no sections.
    """


class PendingChannelDefinitionsStlMessageLocation(BaseModel):
    latitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's latitude. Place the
    pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    longitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's longitude. Place
    the pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    address: Optional[str] = None
    """Aliases: Venue address.

    Group: Location and contact. Usage: Map it to the place's address (a Telegram
    venue's address). Describe where the place is; drop it where a channel shows the
    pin only.
    """

    name: Optional[str] = None
    """Aliases: Place name, Venue title.

    Group: Location and contact. Usage: Map it to the place's name (a Telegram
    venue's title). Name the place; drop it where a channel shows the pin only.
    """


class PendingChannelDefinitionsStlMessageMedia(BaseModel):
    type: Literal["image", "video", "audio", "document", "animation", "sticker", "voice", "videoNote", "livePhoto"]
    """
    Aliases: Picture, Photos (image); File (document); GIF (animation); Voice note
    (voice). Group: Media attachments. Usage: Read it to pick the channel's media
    kind. Show the file the right way; where a channel lacks the kind, fall back
    (voice and videoNote to audio and video, livePhoto to image, animation to video)
    or drop the item.
    """

    url: Union[str, object]
    """Aliases: Media URL.

    Group: Media attachments. Usage: Read it to fetch or upload the file for the
    channel. Point to the file; never remove it. May be a variable alone ({{name}})
    or contain variables, filled per send, so an approved template can send a
    different file each time.
    """

    thumbnail: Optional[str] = None
    """Aliases: Thumbnail.

    Group: Media attachments. Usage: Map it to the RCS thumbnail or the Viber video
    thumbnail. Show a preview while the file loads; drop it where a channel makes
    its own.
    """


class PendingChannelDefinitionsStlMessageOffer(BaseModel):
    """Aliases: Limited-time offer.

    Group: Commerce and offers. Usage: Map it to the WhatsApp limited-time offer's expiry date and countdown timer; elsewhere write the expiry as a date in the body. Show how long an offer lasts; elsewhere a good candidate to simplify into a date in the body.
    """

    countdown: Optional[bool] = None
    """Aliases: Countdown timer.

    Group: Commerce and offers. Usage: Map it to the offer's countdown timer
    (WhatsApp's has_expiration). Show the time left; false shows no expiry, and an
    offer without a countdown may leave out expiry.
    """

    expiry: Union[str, object, None] = None
    """Aliases: Expiry date.

    Group: Commerce and offers. Usage: Map it to the offer's expiry date. Say when
    the offer ends. May be a variable ({{name}}) filled with an ISO 8601 date-time
    per send. Required unless countdown is false.
    """


class PendingChannelDefinitionsStlMessageTemplateVariables(BaseModel):
    example: str
    """Aliases: Sample value.

    Group: Approved templates and free-form messages. Usage: Send it as the
    variable's sample for template review, and show it in previews. Not needed on
    free-form channels.
    """

    default: Optional[str] = None
    """Aliases: Fallback value, Saved value.

    Group: Approved templates and free-form messages. Usage: Fill the variable with
    it when a send gives no value, so the variable is optional; a send that gives
    one overrides it. Leave it out to make every send give a value.
    """

    pattern: Optional[str] = None
    """Aliases: Format, Validation, Regex.

    Group: Approved templates and free-form messages. Usage: Refuse a send whose
    value for the variable does not match this regular expression, which is not
    anchored: write ^ and $ to match the whole value. The example and the default
    must match it. Only for a variable standing for text; a file's address, a
    coordinate or a date-time has its own format.
    """


class PendingChannelDefinitionsStlMessageTemplate(BaseModel):
    """Aliases: Message template, Templates.

    Group: Approved templates and free-form messages. Usage: Map it to the channel's template object where one exists (WhatsApp; Viber in Russia, Ukraine and Belarus) to submit for approval; free-form channels read only its variables. Leave it out for a free-form message.
    """

    category: Optional[Literal["marketing", "utility", "authentication"]] = None
    """Aliases: Template category.

    Group: Approved templates and free-form messages. Usage: Map it to the template
    category for review, and check category-only features against it (a carousel is
    marketing only; a location header is utility and marketing only). Drop it on
    free-form channels.
    """

    name: Optional[str] = None
    """Aliases: Template name.

    Group: Approved templates and free-form messages. Usage: Map it to the template
    name when submitting for approval. Not used on free-form channels; drop it
    there.
    """

    variables: Optional[Dict[str, PendingChannelDefinitionsStlMessageTemplateVariables]] = None
    """Aliases: Variables.

    Group: Approved templates and free-form messages. Usage: Read it to find each
    {{name}} in the text and its example value; send the examples for template
    review and fill the real values at send time. Keep it on every channel that
    sends personalized text.
    """


class PendingChannelDefinitionsStlMessage(BaseModel):
    """One message written in STL.

    Shared properties work on every channel that has the feature; x_<channel> blocks hold features only one channel has. Channel limits live in the descriptions, not in the shared properties, because they differ per channel. Extension blocks do encode their channel's limits.
    """

    body: str
    """Aliases: Body, SMS body, Text, Caption, Content, Description, Prompt, Paragraph.

    Group: Text and length limits. Usage: Map it to the channel's main text field
    (body, text, caption, card description or list prompt). Show the main message
    text; every channel supports it, so never remove it.
    """

    stl_version: Literal["1.0"] = FieldInfo(alias="stlVersion")
    """Aliases: none.

    Group: none (document). Usage: Read it first to choose the parsing rules for the
    rest of the message. Never remove it.
    """

    auth: Optional[PendingChannelDefinitionsStlMessageAuth] = None
    """Aliases: Authentication template.

    Group: Payments and authentication. Usage: Map it to the WhatsApp authentication
    template or an RCS one-time code read by the SMS Retriever API. Give the
    recipient a one-time code; where a channel has no code feature, a good candidate
    to fall back to a code in the body.
    """

    buttons: Optional[List[PendingChannelDefinitionsStlMessageButton]] = None
    """Aliases: Buttons, Suggestions, Suggested actions, Keyboards, CTA.

    Group: Buttons and suggested replies. Usage: Map each item to the channel's
    buttons, suggestions, keyboard or quick replies. Let the recipient reply or act
    in one tap; past a channel's limit, drop the last items first. Where a channel
    lacks a type, put its link, number or code in the body, or drop it.
    """

    card: Optional[PendingChannelDefinitionsStlMessageCard] = None

    carousel: Optional[PendingChannelDefinitionsStlMessageCarousel] = None
    """Aliases: Carousel, Media card carousel, Rich media, Slideshow.

    Group: Carousel. Usage: Map it to the WhatsApp media card carousel, the RCS
    carousel, the Viber carousel or a Telegram media group or slideshow. Show
    several cards to swipe through; where a channel has no carousel, a good
    candidate to cut to its first card or to turn into a list.
    """

    contact: Optional[PendingChannelDefinitionsStlMessageContact] = None

    footer: Optional[str] = None
    """Aliases: Footer.

    Group: Footer. Usage: Map it to the WhatsApp footer. Show a short static note
    under the body; a good candidate for removal, or for folding into the body,
    elsewhere.
    """

    format: Optional[Literal["plain", "markdown"]] = None
    """Aliases: Formatting; Markdown (markdown).

    Group: Text formatting. Usage: Read it to turn STL marks in the text into the
    channel's markup. Where a channel has no formatting, strip the marks and keep
    the words; a good candidate to simplify to plain.
    """

    header: Optional[str] = None
    """Aliases: Header, Bubble title.

    Group: Header. Usage: Map it to the WhatsApp text header, the RCS card title, or
    the Apple bubble title (on a text message, its bold subject). Show a short title
    above the body; a good candidate to fold into the first line of the body where a
    channel has no header.
    """

    link: Optional[PendingChannelDefinitionsStlMessageLink] = None
    """Aliases: Link preview, Rich link, URL message.

    Group: Other message types. Usage: Map it to an RCS link preview, an Apple rich
    link or a Viber URL message. Show a web page as a tappable preview; elsewhere a
    good candidate to simplify into the URL in the body.
    """

    list: Optional[PendingChannelDefinitionsStlMessageList] = None
    """Aliases: List message, List picker.

    Group: Lists and pickers. Usage: Map it to the Viber list message or the Apple
    list picker; the body is the list's prompt. Let the recipient pick from a menu;
    elsewhere a good candidate to simplify into reply buttons or numbered lines in
    the body.
    """

    location: Optional[PendingChannelDefinitionsStlMessageLocation] = None

    media: Optional[List[PendingChannelDefinitionsStlMessageMedia]] = None
    """Aliases: Media, Attachments, Header media, Media group.

    Group: Media attachments. Usage: Map each item to the channel's media field
    (header media, attachment, picture, file, or a Telegram media group). Show files
    with the message; where a channel takes fewer items, send the rest as messages
    of their own or drop them.
    """

    offer: Optional[PendingChannelDefinitionsStlMessageOffer] = None
    """Aliases: Limited-time offer.

    Group: Commerce and offers. Usage: Map it to the WhatsApp limited-time offer's
    expiry date and countdown timer; elsewhere write the expiry as a date in the
    body. Show how long an offer lasts; elsewhere a good candidate to simplify into
    a date in the body.
    """

    subject: Optional[str] = None
    """Aliases: Subject, MMS subject.

    Group: Header. Usage: Map it to the MMS subject line. Show a short line above
    the message where the channel has a subject; channels without one ignore it, so
    never fold it into the body.
    """

    template: Optional[PendingChannelDefinitionsStlMessageTemplate] = None
    """Aliases: Message template, Templates.

    Group: Approved templates and free-form messages. Usage: Map it to the channel's
    template object where one exists (WhatsApp; Viber in Russia, Ukraine and
    Belarus) to submit for approval; free-form channels read only its variables.
    Leave it out for a free-form message.
    """


PendingChannelDefinitions: TypeAlias = Union[TemplateDefinition, PendingChannelDefinitionsStlMessage]


class PendingDefinitionStlMessageAuthApp(BaseModel):
    package_name: str = FieldInfo(alias="packageName")
    """Aliases: Package name.

    Group: Payments and authentication. Usage: Map it to the Android package name of
    the app that fills in the code. Name the app; never remove it.
    """

    signature_hash: str = FieldInfo(alias="signatureHash")
    """Aliases: App signature hash.

    Group: Payments and authentication. Usage: Map it to the app's 11-character
    signing-key hash, the one Android's SMS Retriever uses. Prove the app is the one
    named; never remove it.
    """


class PendingDefinitionStlMessageAuth(BaseModel):
    """Aliases: Authentication template.

    Group: Payments and authentication. Usage: Map it to the WhatsApp authentication template or an RCS one-time code read by the SMS Retriever API. Give the recipient a one-time code; where a channel has no code feature, a good candidate to fall back to a code in the body.
    """

    code: str
    """Aliases: OTP code.

    Group: Payments and authentication. Usage: Map it to the one-time code (on
    WhatsApp, the only variable). Give the recipient the code; never remove it.
    """

    method: Literal["otp"]
    """Aliases: OTP (otp).

    Group: Payments and authentication. Usage: Read it to choose the kind of
    authentication; STL 1.0 has one-time codes only. Never remove it.
    """

    apps: Optional[List[PendingDefinitionStlMessageAuthApp]] = None
    """Aliases: Supported apps, Autofill apps.

    Group: Payments and authentication. Usage: Map it to WhatsApp's supported apps
    for a one-tap button. Needed for one-tap; other channels ignore it today.
    """

    delivery: Optional[Literal["copyCode", "oneTap"]] = None
    """Aliases: OTP button; Copy code (copyCode); One-tap (oneTap).

    Group: Payments and authentication. Usage: Map it to the WhatsApp authentication
    button type. Let the recipient copy or autofill the code in one tap; drop it on
    channels without code buttons.
    """

    expiry_minutes: Optional[int] = FieldInfo(alias="expiryMinutes", default=None)
    """Aliases: Code expiration, Expiry note.

    Group: Payments and authentication. Usage: Map it to the expiry footer WhatsApp
    adds ("This code expires in 10 minutes."). Say how long the code lasts; other
    channels ignore it, since their text is the body.
    """

    label: Optional[str] = None
    """Aliases: Button label.

    Group: Payments and authentication. Usage: Map it to the label of the code
    button. Name the action; channels that set their own label ignore it.
    """

    security_note: Optional[bool] = FieldInfo(alias="securityNote", default=None)
    """Aliases: Security recommendation.

    Group: Payments and authentication. Usage: Map it to the security line WhatsApp
    adds after the code ("For your security, do not share this code."). Warn the
    recipient not to share the code; other channels ignore it, since their text is
    the body.
    """


class PendingDefinitionStlMessageButtonEvent(BaseModel):
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS create-calendar-event action adds. Save the event to the recipient's calendar; required for calendar.
    """

    end: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's end time.
    Place the event in the calendar; never remove it.
    """

    start: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's start time.
    Place the event in the calendar; never remove it.
    """

    title: str
    """Aliases: Event title.

    Group: Buttons and suggested replies. Usage: Map it to the event title (RCS up
    to 100 characters). Name the event; never remove it.
    """

    body: Optional[str] = None
    """Aliases: Event description.

    Group: Buttons and suggested replies. Usage: Map it to the event description
    (RCS up to 500 characters). Describe the event; a good candidate to remove when
    space is short.
    """


class PendingDefinitionStlMessageButtonLocation(BaseModel):
    latitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's latitude. Place the
    pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    longitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's longitude. Place
    the pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    address: Optional[str] = None
    """Aliases: Venue address.

    Group: Location and contact. Usage: Map it to the place's address (a Telegram
    venue's address). Describe where the place is; drop it where a channel shows the
    pin only.
    """

    name: Optional[str] = None
    """Aliases: Place name, Venue title.

    Group: Location and contact. Usage: Map it to the place's name (a Telegram
    venue's title). Name the place; drop it where a channel shows the pin only.
    """


class PendingDefinitionStlMessageButton(BaseModel):
    label: str
    """Aliases: Button label.

    Group: Buttons and suggested replies. Usage: Map it to the button's text. Name
    the action; never remove it, and shorten it to the channel's limit (25 on
    WhatsApp and RCS, 30 on Viber).
    """

    type: Literal["reply", "url", "call", "copyCode", "shareLocation", "viewLocation", "calendar", "flow"]
    """
    Aliases: Quick reply, Suggested reply, Callback (reply); URL button, Open URL,
    Mini App, Web app (url); Phone number, Dial (call); Copy code, Copy-text, Coupon
    code (copyCode); Share location, Request location (shareLocation); View location
    (viewLocation); Create calendar event (calendar); WhatsApp Flow (flow). Group:
    Buttons and suggested replies. Usage: Read it to pick the channel's button kind.
    Do the right thing on tap; drop the button where a channel lacks the kind.
    """

    code: Optional[str] = None
    """Aliases: Code.

    Group: Buttons and suggested replies. Usage: Map it to the code a copyCode
    button copies (WhatsApp up to 20 characters). Put the code on the clipboard;
    required for copyCode.
    """

    event: Optional[PendingDefinitionStlMessageButtonEvent] = None
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS
    create-calendar-event action adds. Save the event to the recipient's calendar;
    required for calendar.
    """

    flow_id: Optional[str] = FieldInfo(alias="flowId", default=None)
    """Aliases: Flow ID.

    Group: Buttons and suggested replies. Usage: Map it to the flow_id of a WhatsApp
    FLOW button: the id WhatsApp Manager shows for a Flow published on the WhatsApp
    account that sends the template. Open the Flow; required for flow. Only WhatsApp
    shows a flow button; drop it on every other channel.
    """

    location: Optional[PendingDefinitionStlMessageButtonLocation] = None

    open: Optional[Literal["browser", "webview"]] = None
    """Aliases: Webview (webview).

    Group: Buttons and suggested replies. Usage: Map it to the RCS browser or
    webview choice, or a Telegram Mini App for webview. Open the page in a browser
    or inside the chat; where a channel opens a browser only, a good candidate to
    remove.
    """

    payload: Optional[str] = None
    """Aliases: Postback data, Callback data.

    Group: Buttons and suggested replies. Usage: Send it back when a reply button is
    tapped (RCS up to 2,048 characters; Telegram 1–64 bytes). Tell the replies
    apart; where a channel sends back the label only, a good candidate to remove.
    """

    phone: Optional[str] = None
    """Aliases: Number.

    Group: Buttons and suggested replies. Usage: Map it to the number a call button
    dials (WhatsApp 20 characters). Start a phone call; required for call.
    """

    size: Optional[Literal["full", "half", "tall"]] = None
    """Aliases: Webview mode.

    Group: Buttons and suggested replies. Usage: Map it to the RCS webview mode.
    Size the in-chat page; drop it on every other channel.
    """

    url: Optional[object] = None
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the address a url button
    opens (WhatsApp up to 2,000 characters with 1 variable at the end; Viber 1,000).
    Open the page; required for url.
    """


class PendingDefinitionStlMessageCardButtonEvent(BaseModel):
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS create-calendar-event action adds. Save the event to the recipient's calendar; required for calendar.
    """

    end: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's end time.
    Place the event in the calendar; never remove it.
    """

    start: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's start time.
    Place the event in the calendar; never remove it.
    """

    title: str
    """Aliases: Event title.

    Group: Buttons and suggested replies. Usage: Map it to the event title (RCS up
    to 100 characters). Name the event; never remove it.
    """

    body: Optional[str] = None
    """Aliases: Event description.

    Group: Buttons and suggested replies. Usage: Map it to the event description
    (RCS up to 500 characters). Describe the event; a good candidate to remove when
    space is short.
    """


class PendingDefinitionStlMessageCardButtonLocation(BaseModel):
    latitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's latitude. Place the
    pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    longitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's longitude. Place
    the pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    address: Optional[str] = None
    """Aliases: Venue address.

    Group: Location and contact. Usage: Map it to the place's address (a Telegram
    venue's address). Describe where the place is; drop it where a channel shows the
    pin only.
    """

    name: Optional[str] = None
    """Aliases: Place name, Venue title.

    Group: Location and contact. Usage: Map it to the place's name (a Telegram
    venue's title). Name the place; drop it where a channel shows the pin only.
    """


class PendingDefinitionStlMessageCardButton(BaseModel):
    label: str
    """Aliases: Button label.

    Group: Buttons and suggested replies. Usage: Map it to the button's text. Name
    the action; never remove it, and shorten it to the channel's limit (25 on
    WhatsApp and RCS, 30 on Viber).
    """

    type: Literal["reply", "url", "call", "copyCode", "shareLocation", "viewLocation", "calendar", "flow"]
    """
    Aliases: Quick reply, Suggested reply, Callback (reply); URL button, Open URL,
    Mini App, Web app (url); Phone number, Dial (call); Copy code, Copy-text, Coupon
    code (copyCode); Share location, Request location (shareLocation); View location
    (viewLocation); Create calendar event (calendar); WhatsApp Flow (flow). Group:
    Buttons and suggested replies. Usage: Read it to pick the channel's button kind.
    Do the right thing on tap; drop the button where a channel lacks the kind.
    """

    code: Optional[str] = None
    """Aliases: Code.

    Group: Buttons and suggested replies. Usage: Map it to the code a copyCode
    button copies (WhatsApp up to 20 characters). Put the code on the clipboard;
    required for copyCode.
    """

    event: Optional[PendingDefinitionStlMessageCardButtonEvent] = None
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS
    create-calendar-event action adds. Save the event to the recipient's calendar;
    required for calendar.
    """

    flow_id: Optional[str] = FieldInfo(alias="flowId", default=None)
    """Aliases: Flow ID.

    Group: Buttons and suggested replies. Usage: Map it to the flow_id of a WhatsApp
    FLOW button: the id WhatsApp Manager shows for a Flow published on the WhatsApp
    account that sends the template. Open the Flow; required for flow. Only WhatsApp
    shows a flow button; drop it on every other channel.
    """

    location: Optional[PendingDefinitionStlMessageCardButtonLocation] = None

    open: Optional[Literal["browser", "webview"]] = None
    """Aliases: Webview (webview).

    Group: Buttons and suggested replies. Usage: Map it to the RCS browser or
    webview choice, or a Telegram Mini App for webview. Open the page in a browser
    or inside the chat; where a channel opens a browser only, a good candidate to
    remove.
    """

    payload: Optional[str] = None
    """Aliases: Postback data, Callback data.

    Group: Buttons and suggested replies. Usage: Send it back when a reply button is
    tapped (RCS up to 2,048 characters; Telegram 1–64 bytes). Tell the replies
    apart; where a channel sends back the label only, a good candidate to remove.
    """

    phone: Optional[str] = None
    """Aliases: Number.

    Group: Buttons and suggested replies. Usage: Map it to the number a call button
    dials (WhatsApp 20 characters). Start a phone call; required for call.
    """

    size: Optional[Literal["full", "half", "tall"]] = None
    """Aliases: Webview mode.

    Group: Buttons and suggested replies. Usage: Map it to the RCS webview mode.
    Size the in-chat page; drop it on every other channel.
    """

    url: Optional[object] = None
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the address a url button
    opens (WhatsApp up to 2,000 characters with 1 variable at the end; Viber 1,000).
    Open the page; required for url.
    """


class PendingDefinitionStlMessageCardLayout(BaseModel):
    """Aliases: Card layout.

    Group: Rich card. Usage: Map it to the RCS standalone card's orientation and media height. Arrange the card; drop it on every other channel.
    """

    media_height: Optional[Literal["short", "medium", "tall"]] = FieldInfo(alias="mediaHeight", default=None)
    """Aliases: Media height.

    Group: Rich card. Usage: Map it to the RCS media height (short 112, medium 168,
    tall 264 DP). Size the card's media; drop it elsewhere.
    """

    orientation: Optional[Literal["vertical", "horizontal"]] = None
    """Aliases: Card orientation.

    Group: Rich card. Usage: Map it to the RCS card orientation. Put the media above
    or beside the text; drop it elsewhere.
    """


class PendingDefinitionStlMessageCardMedia(BaseModel):
    type: Literal["image", "video", "audio", "document", "animation", "sticker", "voice", "videoNote", "livePhoto"]
    """
    Aliases: Picture, Photos (image); File (document); GIF (animation); Voice note
    (voice). Group: Media attachments. Usage: Read it to pick the channel's media
    kind. Show the file the right way; where a channel lacks the kind, fall back
    (voice and videoNote to audio and video, livePhoto to image, animation to video)
    or drop the item.
    """

    url: Union[str, object]
    """Aliases: Media URL.

    Group: Media attachments. Usage: Read it to fetch or upload the file for the
    channel. Point to the file; never remove it. May be a variable alone ({{name}})
    or contain variables, filled per send, so an approved template can send a
    different file each time.
    """

    thumbnail: Optional[str] = None
    """Aliases: Thumbnail.

    Group: Media attachments. Usage: Map it to the RCS thumbnail or the Viber video
    thumbnail. Show a preview while the file loads; drop it where a channel makes
    its own.
    """


class PendingDefinitionStlMessageCard(BaseModel):
    body: Optional[str] = None
    """Aliases: Card body.

    Group: Rich card. Usage: Map it to the card text (RCS description 2,000;
    WhatsApp card body 160; Viber content 1,000, 200 recommended). Describe the
    card; shorten it to the channel's limit.
    """

    buttons: Optional[List[PendingDefinitionStlMessageCardButton]] = None
    """Aliases: Card buttons, Card suggestions.

    Group: Rich card. Usage: Map each item to a card button (RCS up to 4, WhatsApp
    carousel up to 2). Let the recipient act on this card; past the limit, drop the
    last items.
    """

    layout: Optional[PendingDefinitionStlMessageCardLayout] = None
    """Aliases: Card layout.

    Group: Rich card. Usage: Map it to the RCS standalone card's orientation and
    media height. Arrange the card; drop it on every other channel.
    """

    media: Optional[PendingDefinitionStlMessageCardMedia] = None

    title: Optional[str] = None
    """Aliases: Title, Card title.

    Group: Rich card. Usage: Map it to the card title (RCS 200 characters; Viber
    38). Name the card; a good candidate to fold into the card text where a channel
    has no card title (WhatsApp).
    """


class PendingDefinitionStlMessageCarouselCardButtonEvent(BaseModel):
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS create-calendar-event action adds. Save the event to the recipient's calendar; required for calendar.
    """

    end: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's end time.
    Place the event in the calendar; never remove it.
    """

    start: datetime
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's start time.
    Place the event in the calendar; never remove it.
    """

    title: str
    """Aliases: Event title.

    Group: Buttons and suggested replies. Usage: Map it to the event title (RCS up
    to 100 characters). Name the event; never remove it.
    """

    body: Optional[str] = None
    """Aliases: Event description.

    Group: Buttons and suggested replies. Usage: Map it to the event description
    (RCS up to 500 characters). Describe the event; a good candidate to remove when
    space is short.
    """


class PendingDefinitionStlMessageCarouselCardButtonLocation(BaseModel):
    latitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's latitude. Place the
    pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    longitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's longitude. Place
    the pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    address: Optional[str] = None
    """Aliases: Venue address.

    Group: Location and contact. Usage: Map it to the place's address (a Telegram
    venue's address). Describe where the place is; drop it where a channel shows the
    pin only.
    """

    name: Optional[str] = None
    """Aliases: Place name, Venue title.

    Group: Location and contact. Usage: Map it to the place's name (a Telegram
    venue's title). Name the place; drop it where a channel shows the pin only.
    """


class PendingDefinitionStlMessageCarouselCardButton(BaseModel):
    label: str
    """Aliases: Button label.

    Group: Buttons and suggested replies. Usage: Map it to the button's text. Name
    the action; never remove it, and shorten it to the channel's limit (25 on
    WhatsApp and RCS, 30 on Viber).
    """

    type: Literal["reply", "url", "call", "copyCode", "shareLocation", "viewLocation", "calendar", "flow"]
    """
    Aliases: Quick reply, Suggested reply, Callback (reply); URL button, Open URL,
    Mini App, Web app (url); Phone number, Dial (call); Copy code, Copy-text, Coupon
    code (copyCode); Share location, Request location (shareLocation); View location
    (viewLocation); Create calendar event (calendar); WhatsApp Flow (flow). Group:
    Buttons and suggested replies. Usage: Read it to pick the channel's button kind.
    Do the right thing on tap; drop the button where a channel lacks the kind.
    """

    code: Optional[str] = None
    """Aliases: Code.

    Group: Buttons and suggested replies. Usage: Map it to the code a copyCode
    button copies (WhatsApp up to 20 characters). Put the code on the clipboard;
    required for copyCode.
    """

    event: Optional[PendingDefinitionStlMessageCarouselCardButtonEvent] = None
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS
    create-calendar-event action adds. Save the event to the recipient's calendar;
    required for calendar.
    """

    flow_id: Optional[str] = FieldInfo(alias="flowId", default=None)
    """Aliases: Flow ID.

    Group: Buttons and suggested replies. Usage: Map it to the flow_id of a WhatsApp
    FLOW button: the id WhatsApp Manager shows for a Flow published on the WhatsApp
    account that sends the template. Open the Flow; required for flow. Only WhatsApp
    shows a flow button; drop it on every other channel.
    """

    location: Optional[PendingDefinitionStlMessageCarouselCardButtonLocation] = None

    open: Optional[Literal["browser", "webview"]] = None
    """Aliases: Webview (webview).

    Group: Buttons and suggested replies. Usage: Map it to the RCS browser or
    webview choice, or a Telegram Mini App for webview. Open the page in a browser
    or inside the chat; where a channel opens a browser only, a good candidate to
    remove.
    """

    payload: Optional[str] = None
    """Aliases: Postback data, Callback data.

    Group: Buttons and suggested replies. Usage: Send it back when a reply button is
    tapped (RCS up to 2,048 characters; Telegram 1–64 bytes). Tell the replies
    apart; where a channel sends back the label only, a good candidate to remove.
    """

    phone: Optional[str] = None
    """Aliases: Number.

    Group: Buttons and suggested replies. Usage: Map it to the number a call button
    dials (WhatsApp 20 characters). Start a phone call; required for call.
    """

    size: Optional[Literal["full", "half", "tall"]] = None
    """Aliases: Webview mode.

    Group: Buttons and suggested replies. Usage: Map it to the RCS webview mode.
    Size the in-chat page; drop it on every other channel.
    """

    url: Optional[object] = None
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the address a url button
    opens (WhatsApp up to 2,000 characters with 1 variable at the end; Viber 1,000).
    Open the page; required for url.
    """


class PendingDefinitionStlMessageCarouselCardMedia(BaseModel):
    type: Literal["image", "video", "audio", "document", "animation", "sticker", "voice", "videoNote", "livePhoto"]
    """
    Aliases: Picture, Photos (image); File (document); GIF (animation); Voice note
    (voice). Group: Media attachments. Usage: Read it to pick the channel's media
    kind. Show the file the right way; where a channel lacks the kind, fall back
    (voice and videoNote to audio and video, livePhoto to image, animation to video)
    or drop the item.
    """

    url: Union[str, object]
    """Aliases: Media URL.

    Group: Media attachments. Usage: Read it to fetch or upload the file for the
    channel. Point to the file; never remove it. May be a variable alone ({{name}})
    or contain variables, filled per send, so an approved template can send a
    different file each time.
    """

    thumbnail: Optional[str] = None
    """Aliases: Thumbnail.

    Group: Media attachments. Usage: Map it to the RCS thumbnail or the Viber video
    thumbnail. Show a preview while the file loads; drop it where a channel makes
    its own.
    """


class PendingDefinitionStlMessageCarouselCard(BaseModel):
    body: Optional[str] = None
    """Aliases: Card body.

    Group: Rich card. Usage: Map it to the card text (RCS description 2,000;
    WhatsApp card body 160; Viber content 1,000, 200 recommended). Describe the
    card; shorten it to the channel's limit.
    """

    buttons: Optional[List[PendingDefinitionStlMessageCarouselCardButton]] = None
    """Aliases: Card buttons, Card suggestions.

    Group: Rich card. Usage: Map each item to a card button (RCS up to 4, WhatsApp
    carousel up to 2). Let the recipient act on this card; past the limit, drop the
    last items.
    """

    media: Optional[PendingDefinitionStlMessageCarouselCardMedia] = None

    title: Optional[str] = None
    """Aliases: Title, Card title.

    Group: Rich card. Usage: Map it to the card title (RCS 200 characters; Viber
    38). Name the card; a good candidate to fold into the card text where a channel
    has no card title (WhatsApp).
    """


class PendingDefinitionStlMessageCarousel(BaseModel):
    """Aliases: Carousel, Media card carousel, Rich media, Slideshow.

    Group: Carousel. Usage: Map it to the WhatsApp media card carousel, the RCS carousel, the Viber carousel or a Telegram media group or slideshow. Show several cards to swipe through; where a channel has no carousel, a good candidate to cut to its first card or to turn into a list.
    """

    cards: List[PendingDefinitionStlMessageCarouselCard]
    """Aliases: Cards.

    Group: Carousel. Usage: Map each item to one carousel card, in order. Show one
    swipeable card per item; past a channel's count (Viber 2–5), drop the last
    cards.
    """

    width: Optional[Literal["small", "medium"]] = None
    """Aliases: Card width.

    Group: Carousel. Usage: Map it to the RCS carousel card width (small 180 DP,
    medium 296 DP). Size the cards; drop it on every other channel.
    """


class PendingDefinitionStlMessageContact(BaseModel):
    name: str
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the contact card's name. Name the
    contact; never remove it.
    """

    phone: Optional[str] = None
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the contact card's phone number.
    Let the recipient save or call the number; keep it where the channel's card
    takes one.
    """


class PendingDefinitionStlMessageLink(BaseModel):
    """Aliases: Link preview, Rich link, URL message.

    Group: Other message types. Usage: Map it to an RCS link preview, an Apple rich link or a Viber URL message. Show a web page as a tappable preview; elsewhere a good candidate to simplify into the URL in the body.
    """

    url: str
    """Aliases: none.

    Group: Other message types. Usage: Map it to the previewed page's address. Open
    the page; never remove it.
    """


class PendingDefinitionStlMessageListSectionItem(BaseModel):
    id: str
    """Aliases: none.

    Group: Lists and pickers. Usage: Send it back as the answer when the option is
    picked. Keep it on every channel that has lists.
    """

    title: str
    """Aliases: Item title.

    Group: Lists and pickers. Usage: Map it to the option's text. Name the option;
    never remove it.
    """

    image: Optional[str] = None
    """Aliases: Item image.

    Group: Lists and pickers. Usage: Map it to the Apple list picker item image
    (60×60 pt, 180 px @3x). Show a picture beside the option; drop it on Viber.
    """

    subtitle: Optional[str] = None
    """Aliases: Item subtitle.

    Group: Lists and pickers. Usage: Map it to the WhatsApp list row description (72
    characters) or the Apple list picker item subtitle. Add a second line to the
    option; drop it on Viber.
    """


class PendingDefinitionStlMessageListSection(BaseModel):
    items: List[PendingDefinitionStlMessageListSectionItem]
    """Aliases: Selectable replies, Items.

    Group: Lists and pickers. Usage: Map each item to one list option. Show the
    options to pick from; past a channel's count (Viber 2–5), drop the last items.
    """

    multiple: Optional[bool] = None
    """Aliases: Multi-select.

    Group: Lists and pickers. Usage: Map it to the Apple per-section multi-select
    flag. Let the recipient pick more than one option; where a channel allows one
    pick only, a good candidate to remove.
    """

    title: Optional[str] = None
    """Aliases: Section title.

    Group: Lists and pickers. Usage: Map it to the Apple list picker section title.
    Name a group of options; drop it where a channel has no sections.
    """


class PendingDefinitionStlMessageList(BaseModel):
    """Aliases: List message, List picker.

    Group: Lists and pickers. Usage: Map it to the Viber list message or the Apple list picker; the body is the list's prompt. Let the recipient pick from a menu; elsewhere a good candidate to simplify into reply buttons or numbered lines in the body.
    """

    sections: List[PendingDefinitionStlMessageListSection]
    """Aliases: Sections.

    Group: Lists and pickers. Usage: Map each item to an Apple list picker section;
    Viber takes one section. Group the options; merge them into one section where a
    channel has no sections.
    """


class PendingDefinitionStlMessageLocation(BaseModel):
    latitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's latitude. Place the
    pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    longitude: Union[float, str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's longitude. Place
    the pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    address: Optional[str] = None
    """Aliases: Venue address.

    Group: Location and contact. Usage: Map it to the place's address (a Telegram
    venue's address). Describe where the place is; drop it where a channel shows the
    pin only.
    """

    name: Optional[str] = None
    """Aliases: Place name, Venue title.

    Group: Location and contact. Usage: Map it to the place's name (a Telegram
    venue's title). Name the place; drop it where a channel shows the pin only.
    """


class PendingDefinitionStlMessageMedia(BaseModel):
    type: Literal["image", "video", "audio", "document", "animation", "sticker", "voice", "videoNote", "livePhoto"]
    """
    Aliases: Picture, Photos (image); File (document); GIF (animation); Voice note
    (voice). Group: Media attachments. Usage: Read it to pick the channel's media
    kind. Show the file the right way; where a channel lacks the kind, fall back
    (voice and videoNote to audio and video, livePhoto to image, animation to video)
    or drop the item.
    """

    url: Union[str, object]
    """Aliases: Media URL.

    Group: Media attachments. Usage: Read it to fetch or upload the file for the
    channel. Point to the file; never remove it. May be a variable alone ({{name}})
    or contain variables, filled per send, so an approved template can send a
    different file each time.
    """

    thumbnail: Optional[str] = None
    """Aliases: Thumbnail.

    Group: Media attachments. Usage: Map it to the RCS thumbnail or the Viber video
    thumbnail. Show a preview while the file loads; drop it where a channel makes
    its own.
    """


class PendingDefinitionStlMessageOffer(BaseModel):
    """Aliases: Limited-time offer.

    Group: Commerce and offers. Usage: Map it to the WhatsApp limited-time offer's expiry date and countdown timer; elsewhere write the expiry as a date in the body. Show how long an offer lasts; elsewhere a good candidate to simplify into a date in the body.
    """

    countdown: Optional[bool] = None
    """Aliases: Countdown timer.

    Group: Commerce and offers. Usage: Map it to the offer's countdown timer
    (WhatsApp's has_expiration). Show the time left; false shows no expiry, and an
    offer without a countdown may leave out expiry.
    """

    expiry: Union[str, object, None] = None
    """Aliases: Expiry date.

    Group: Commerce and offers. Usage: Map it to the offer's expiry date. Say when
    the offer ends. May be a variable ({{name}}) filled with an ISO 8601 date-time
    per send. Required unless countdown is false.
    """


class PendingDefinitionStlMessageTemplateVariables(BaseModel):
    example: str
    """Aliases: Sample value.

    Group: Approved templates and free-form messages. Usage: Send it as the
    variable's sample for template review, and show it in previews. Not needed on
    free-form channels.
    """

    default: Optional[str] = None
    """Aliases: Fallback value, Saved value.

    Group: Approved templates and free-form messages. Usage: Fill the variable with
    it when a send gives no value, so the variable is optional; a send that gives
    one overrides it. Leave it out to make every send give a value.
    """

    pattern: Optional[str] = None
    """Aliases: Format, Validation, Regex.

    Group: Approved templates and free-form messages. Usage: Refuse a send whose
    value for the variable does not match this regular expression, which is not
    anchored: write ^ and $ to match the whole value. The example and the default
    must match it. Only for a variable standing for text; a file's address, a
    coordinate or a date-time has its own format.
    """


class PendingDefinitionStlMessageTemplate(BaseModel):
    """Aliases: Message template, Templates.

    Group: Approved templates and free-form messages. Usage: Map it to the channel's template object where one exists (WhatsApp; Viber in Russia, Ukraine and Belarus) to submit for approval; free-form channels read only its variables. Leave it out for a free-form message.
    """

    category: Optional[Literal["marketing", "utility", "authentication"]] = None
    """Aliases: Template category.

    Group: Approved templates and free-form messages. Usage: Map it to the template
    category for review, and check category-only features against it (a carousel is
    marketing only; a location header is utility and marketing only). Drop it on
    free-form channels.
    """

    name: Optional[str] = None
    """Aliases: Template name.

    Group: Approved templates and free-form messages. Usage: Map it to the template
    name when submitting for approval. Not used on free-form channels; drop it
    there.
    """

    variables: Optional[Dict[str, PendingDefinitionStlMessageTemplateVariables]] = None
    """Aliases: Variables.

    Group: Approved templates and free-form messages. Usage: Read it to find each
    {{name}} in the text and its example value; send the examples for template
    review and fill the real values at send time. Keep it on every channel that
    sends personalized text.
    """


class PendingDefinitionStlMessage(BaseModel):
    """One message written in STL.

    Shared properties work on every channel that has the feature; x_<channel> blocks hold features only one channel has. Channel limits live in the descriptions, not in the shared properties, because they differ per channel. Extension blocks do encode their channel's limits.
    """

    body: str
    """Aliases: Body, SMS body, Text, Caption, Content, Description, Prompt, Paragraph.

    Group: Text and length limits. Usage: Map it to the channel's main text field
    (body, text, caption, card description or list prompt). Show the main message
    text; every channel supports it, so never remove it.
    """

    stl_version: Literal["1.0"] = FieldInfo(alias="stlVersion")
    """Aliases: none.

    Group: none (document). Usage: Read it first to choose the parsing rules for the
    rest of the message. Never remove it.
    """

    auth: Optional[PendingDefinitionStlMessageAuth] = None
    """Aliases: Authentication template.

    Group: Payments and authentication. Usage: Map it to the WhatsApp authentication
    template or an RCS one-time code read by the SMS Retriever API. Give the
    recipient a one-time code; where a channel has no code feature, a good candidate
    to fall back to a code in the body.
    """

    buttons: Optional[List[PendingDefinitionStlMessageButton]] = None
    """Aliases: Buttons, Suggestions, Suggested actions, Keyboards, CTA.

    Group: Buttons and suggested replies. Usage: Map each item to the channel's
    buttons, suggestions, keyboard or quick replies. Let the recipient reply or act
    in one tap; past a channel's limit, drop the last items first. Where a channel
    lacks a type, put its link, number or code in the body, or drop it.
    """

    card: Optional[PendingDefinitionStlMessageCard] = None

    carousel: Optional[PendingDefinitionStlMessageCarousel] = None
    """Aliases: Carousel, Media card carousel, Rich media, Slideshow.

    Group: Carousel. Usage: Map it to the WhatsApp media card carousel, the RCS
    carousel, the Viber carousel or a Telegram media group or slideshow. Show
    several cards to swipe through; where a channel has no carousel, a good
    candidate to cut to its first card or to turn into a list.
    """

    contact: Optional[PendingDefinitionStlMessageContact] = None

    footer: Optional[str] = None
    """Aliases: Footer.

    Group: Footer. Usage: Map it to the WhatsApp footer. Show a short static note
    under the body; a good candidate for removal, or for folding into the body,
    elsewhere.
    """

    format: Optional[Literal["plain", "markdown"]] = None
    """Aliases: Formatting; Markdown (markdown).

    Group: Text formatting. Usage: Read it to turn STL marks in the text into the
    channel's markup. Where a channel has no formatting, strip the marks and keep
    the words; a good candidate to simplify to plain.
    """

    header: Optional[str] = None
    """Aliases: Header, Bubble title.

    Group: Header. Usage: Map it to the WhatsApp text header, the RCS card title, or
    the Apple bubble title (on a text message, its bold subject). Show a short title
    above the body; a good candidate to fold into the first line of the body where a
    channel has no header.
    """

    link: Optional[PendingDefinitionStlMessageLink] = None
    """Aliases: Link preview, Rich link, URL message.

    Group: Other message types. Usage: Map it to an RCS link preview, an Apple rich
    link or a Viber URL message. Show a web page as a tappable preview; elsewhere a
    good candidate to simplify into the URL in the body.
    """

    list: Optional[PendingDefinitionStlMessageList] = None
    """Aliases: List message, List picker.

    Group: Lists and pickers. Usage: Map it to the Viber list message or the Apple
    list picker; the body is the list's prompt. Let the recipient pick from a menu;
    elsewhere a good candidate to simplify into reply buttons or numbered lines in
    the body.
    """

    location: Optional[PendingDefinitionStlMessageLocation] = None

    media: Optional[List[PendingDefinitionStlMessageMedia]] = None
    """Aliases: Media, Attachments, Header media, Media group.

    Group: Media attachments. Usage: Map each item to the channel's media field
    (header media, attachment, picture, file, or a Telegram media group). Show files
    with the message; where a channel takes fewer items, send the rest as messages
    of their own or drop them.
    """

    offer: Optional[PendingDefinitionStlMessageOffer] = None
    """Aliases: Limited-time offer.

    Group: Commerce and offers. Usage: Map it to the WhatsApp limited-time offer's
    expiry date and countdown timer; elsewhere write the expiry as a date in the
    body. Show how long an offer lasts; elsewhere a good candidate to simplify into
    a date in the body.
    """

    subject: Optional[str] = None
    """Aliases: Subject, MMS subject.

    Group: Header. Usage: Map it to the MMS subject line. Show a short line above
    the message where the channel has a subject; channels without one ignore it, so
    never fold it into the body.
    """

    template: Optional[PendingDefinitionStlMessageTemplate] = None
    """Aliases: Message template, Templates.

    Group: Approved templates and free-form messages. Usage: Map it to the channel's
    template object where one exists (WhatsApp; Viber in Russia, Ukraine and
    Belarus) to submit for approval; free-form channels read only its variables.
    Leave it out for a free-form message.
    """


PendingDefinition: TypeAlias = Union[TemplateDefinition, PendingDefinitionStlMessage, Optional[object], None]


class Pending(BaseModel):
    """An edit of a template that is not what the template sends yet."""

    channel_definitions: Optional[Dict[str, PendingChannelDefinitions]] = None
    """
    For a template written as content (STL): the draft's content for the channels
    that have content of their own
    """

    definition: Optional[PendingDefinition] = None
    """
    For a template written as content (STL): the draft's content, when it differs
    from what the template sends
    """

    reason: Optional[str] = None
    """Why it was rejected"""

    status: Optional[str] = None
    """
    PENDING while it is in review, REJECTED once it was rejected, DRAFT for an edit
    not submitted yet
    """

    version: Optional[int] = None
    """The edit's version number"""


class Template(BaseModel):
    """Template response for v3 API"""

    customer_id: str
    """Which customer owns this — the key's own, or the profile named in x-profile-id.

    Says whose resource this is, which the resource's own id does not.
    """

    id: Optional[str] = None
    """Unique template identifier"""

    auto_reply_action: Optional[str] = None
    """
    Which consent keyword this template answers, when it is one of Sent's
    auto-replies: OPT_IN, OPT_OUT, HELP, or OTHER for a customer-defined keyword.
    Null for an ordinary template, and omitted from the response, so its presence is
    the answer to "is this an auto-reply".

    Deliberately not required, unlike CustomerId, even though the same "no single
    mapper" argument applies: NJsonSchema publishes a C# required member in the
    schema's required array, so the contract would have advertised a field this
    response omits for every ordinary template, and a generated client could refuse
    the common case. A compile-time guard is not worth a wrong published contract.
    Every mapping site sets it explicitly, and TemplateResponseSchemaTests pins the
    field as optional so it cannot be reintroduced.
    """

    auto_reply_channel: Optional[str] = None
    """
    Where the auto-reply applies, with auto_reply_number_type and auto_reply_sender:
    the channel (sms, whatsapp, rcs), on sms narrowed to one number type or one of
    the account's own numbers. All absent: the whole account. Read-only here; set in
    the dashboard.
    """

    auto_reply_number_type: Optional[str] = None

    auto_reply_sender: Optional[str] = None

    category: Optional[str] = None
    """Template category: MARKETING, UTILITY, AUTHENTICATION"""

    channel_definitions: Optional[Dict[str, ChannelDefinitions]] = None
    """
    For a template written as content (STL): the content each channel sends in place
    of definition, by channel (sms, mms, whatsapp, rcs). A channel not listed sends
    definition. Omitted for every other template.
    """

    channels: Optional[List[str]] = None
    """
    The channels this template's definition can render on, in canonical order: sms,
    whatsapp, rcs, mms.

    Derived from the definition's body, mirroring each channel's send-time fallback
    chain, so a channel is listed only when a real body would be produced for it:
    SMS reads sms ?? multiChannel, WhatsApp reads whatsapp ?? multiChannel, and RCS
    and MMS read rcs ?? multiChannel ?? sms and mms ?? multiChannel ?? sms. A
    multiChannel body therefore reports all four, and the extra SMS fallback is why
    an sms/whatsapp pair reports RCS and MMS too.

    This says what the content can render on, not what may be sent: sending also
    needs the template approved for that channel, and MMS needs an attachment, from
    media_urls or the template's mms body.
    """

    content_format: Optional[str] = None
    """
    legacy for a template with a definition, or content for one written as content
    (STL)
    """

    created_at: Optional[datetime] = None
    """When the template was created"""

    definition: Optional[Definition] = None
    """
    The template's content per channel, in the shape a create or an update takes, so
    a caller can read what the template says before it sends it.
    """

    is_published: Optional[bool] = None
    """Whether the template is published and active"""

    language: Optional[str] = None
    """Template language code (e.g., en_US)"""

    name: Optional[str] = None
    """Template display name"""

    pending: Optional[Pending] = None
    """An edit of a template that is not what the template sends yet."""

    slug: Optional[str] = None
    """
    The template's slug: a stable, URL-safe name a send can use in place of the id
    (template.slug on POST /v3/messages). Given at creation from the name and never
    changed.
    """

    status: Optional[str] = None
    """Template status: DRAFT, PENDING, APPROVED, REJECTED, PAUSED, DISABLED or
    REVOKED.

    A template created with submit_for_review: false starts as DRAFT and stays there
    until it is submitted.

    Describes what the template sends, as do channels and variables: while an edit
    of an approved template is in review, or after it was rejected, the template
    stays APPROVED and keeps sending its approved content, and the edit is described
    by pending.
    """

    updated_at: Optional[datetime] = None
    """When the template was last updated"""

    variables: Optional[List[str]] = None
    """Template variables for personalization"""

    version: Optional[int] = None
    """
    For a template written as content (STL): the number of the version definition
    shows, the one the template sends or the one asked for with ?version=. Absent
    for a legacy template, and while no version is sent.
    """
