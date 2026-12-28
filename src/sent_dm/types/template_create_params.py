# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from datetime import datetime
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._utils import PropertyInfo
from .template_definition_param import TemplateDefinitionParam

__all__ = [
    "TemplateCreateParams",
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
]


class TemplateCreateParams(TypedDict, total=False):
    auto_create_for_sp: bool
    """
    Create this template automatically on every sender profile of the organization,
    now and in future (default: false). Accepted only from an organization that has
    been enabled for it, and only at creation — it cannot be changed afterwards.
    """

    category: Optional[str]
    """
    Template category: MARKETING, UTILITY, AUTHENTICATION (optional, auto-detected
    if not provided) When nonblank, use MARKETING, UTILITY or AUTHENTICATION.
    """

    channel_definitions: Optional[Dict[str, Optional[object]]]
    """
    STL documents of channels that send content of their own instead of definition,
    by channel name (for example sms). Only with an STL definition; a null value
    gives that channel nothing of its own.
    """

    creation_source: Optional[str]
    """
    Reserved after trimming, ignoring case: from-org-template,
    from-inherited-template, from-agent and from-mcp.
    """

    definition: Definition
    """
    A legacy definition, or an STL document (an object with `stlVersion`, see
    stl.schema.json). Legacy definitions are deprecated and stop being accepted on 1
    March 2027; write templates as STL (an object with `stlVersion`).
    """

    language: Optional[str]
    """Template language code (e.g., en_US) (optional, auto-detected if not provided)"""

    name: Optional[str]
    """Template display name (optional).

    When omitted or blank, a name is generated from the template's content. It can
    be changed afterwards with PUT /v3/templates/{id}. Up to 255 characters after
    trimming.
    """

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    submit_for_review: bool
    """Whether to submit the template for review after creation (default: false)"""

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]


class DefinitionStlMessageAuthApp(TypedDict, total=False):
    package_name: Required[Annotated[str, PropertyInfo(alias="packageName")]]
    """Aliases: Package name.

    Group: Payments and authentication. Usage: Map it to the Android package name of
    the app that fills in the code. Name the app; never remove it.
    """

    signature_hash: Required[Annotated[str, PropertyInfo(alias="signatureHash")]]
    """Aliases: App signature hash.

    Group: Payments and authentication. Usage: Map it to the app's 11-character
    signing-key hash, the one Android's SMS Retriever uses. Prove the app is the one
    named; never remove it.
    """


class DefinitionStlMessageAuth(TypedDict, total=False):
    """Aliases: Authentication template.

    Group: Payments and authentication. Usage: Map it to the WhatsApp authentication template or an RCS one-time code read by the SMS Retriever API. Give the recipient a one-time code; where a channel has no code feature, a good candidate to fall back to a code in the body.
    """

    code: Required[str]
    """Aliases: OTP code.

    Group: Payments and authentication. Usage: Map it to the one-time code (on
    WhatsApp, the only variable). Give the recipient the code; never remove it.
    """

    method: Required[Literal["otp"]]
    """Aliases: OTP (otp).

    Group: Payments and authentication. Usage: Read it to choose the kind of
    authentication; STL 1.0 has one-time codes only. Never remove it.
    """

    apps: Iterable[DefinitionStlMessageAuthApp]
    """Aliases: Supported apps, Autofill apps.

    Group: Payments and authentication. Usage: Map it to WhatsApp's supported apps
    for a one-tap button. Needed for one-tap; other channels ignore it today.
    """

    delivery: Literal["copyCode", "oneTap"]
    """Aliases: OTP button; Copy code (copyCode); One-tap (oneTap).

    Group: Payments and authentication. Usage: Map it to the WhatsApp authentication
    button type. Let the recipient copy or autofill the code in one tap; drop it on
    channels without code buttons.
    """

    expiry_minutes: Annotated[int, PropertyInfo(alias="expiryMinutes")]
    """Aliases: Code expiration, Expiry note.

    Group: Payments and authentication. Usage: Map it to the expiry footer WhatsApp
    adds ("This code expires in 10 minutes."). Say how long the code lasts; other
    channels ignore it, since their text is the body.
    """

    label: str
    """Aliases: Button label.

    Group: Payments and authentication. Usage: Map it to the label of the code
    button. Name the action; channels that set their own label ignore it.
    """

    security_note: Annotated[bool, PropertyInfo(alias="securityNote")]
    """Aliases: Security recommendation.

    Group: Payments and authentication. Usage: Map it to the security line WhatsApp
    adds after the code ("For your security, do not share this code."). Warn the
    recipient not to share the code; other channels ignore it, since their text is
    the body.
    """


class DefinitionStlMessageButtonEvent(TypedDict, total=False):
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS create-calendar-event action adds. Save the event to the recipient's calendar; required for calendar.
    """

    end: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's end time.
    Place the event in the calendar; never remove it.
    """

    start: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's start time.
    Place the event in the calendar; never remove it.
    """

    title: Required[str]
    """Aliases: Event title.

    Group: Buttons and suggested replies. Usage: Map it to the event title (RCS up
    to 100 characters). Name the event; never remove it.
    """

    body: str
    """Aliases: Event description.

    Group: Buttons and suggested replies. Usage: Map it to the event description
    (RCS up to 500 characters). Describe the event; a good candidate to remove when
    space is short.
    """


class DefinitionStlMessageButtonLocation(TypedDict, total=False):
    latitude: Required[Union[float, str]]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's latitude. Place the
    pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    longitude: Required[Union[float, str]]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's longitude. Place
    the pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    address: str
    """Aliases: Venue address.

    Group: Location and contact. Usage: Map it to the place's address (a Telegram
    venue's address). Describe where the place is; drop it where a channel shows the
    pin only.
    """

    name: str
    """Aliases: Place name, Venue title.

    Group: Location and contact. Usage: Map it to the place's name (a Telegram
    venue's title). Name the place; drop it where a channel shows the pin only.
    """


class DefinitionStlMessageButton(TypedDict, total=False):
    label: Required[str]
    """Aliases: Button label.

    Group: Buttons and suggested replies. Usage: Map it to the button's text. Name
    the action; never remove it, and shorten it to the channel's limit (25 on
    WhatsApp and RCS, 30 on Viber).
    """

    type: Required[Literal["reply", "url", "call", "copyCode", "shareLocation", "viewLocation", "calendar", "flow"]]
    """
    Aliases: Quick reply, Suggested reply, Callback (reply); URL button, Open URL,
    Mini App, Web app (url); Phone number, Dial (call); Copy code, Copy-text, Coupon
    code (copyCode); Share location, Request location (shareLocation); View location
    (viewLocation); Create calendar event (calendar); WhatsApp Flow (flow). Group:
    Buttons and suggested replies. Usage: Read it to pick the channel's button kind.
    Do the right thing on tap; drop the button where a channel lacks the kind.
    """

    code: str
    """Aliases: Code.

    Group: Buttons and suggested replies. Usage: Map it to the code a copyCode
    button copies (WhatsApp up to 20 characters). Put the code on the clipboard;
    required for copyCode.
    """

    event: DefinitionStlMessageButtonEvent
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS
    create-calendar-event action adds. Save the event to the recipient's calendar;
    required for calendar.
    """

    flow_id: Annotated[str, PropertyInfo(alias="flowId")]
    """Aliases: Flow ID.

    Group: Buttons and suggested replies. Usage: Map it to the flow_id of a WhatsApp
    FLOW button: the id WhatsApp Manager shows for a Flow published on the WhatsApp
    account that sends the template. Open the Flow; required for flow. Only WhatsApp
    shows a flow button; drop it on every other channel.
    """

    location: DefinitionStlMessageButtonLocation

    open: Literal["browser", "webview"]
    """Aliases: Webview (webview).

    Group: Buttons and suggested replies. Usage: Map it to the RCS browser or
    webview choice, or a Telegram Mini App for webview. Open the page in a browser
    or inside the chat; where a channel opens a browser only, a good candidate to
    remove.
    """

    payload: str
    """Aliases: Postback data, Callback data.

    Group: Buttons and suggested replies. Usage: Send it back when a reply button is
    tapped (RCS up to 2,048 characters; Telegram 1–64 bytes). Tell the replies
    apart; where a channel sends back the label only, a good candidate to remove.
    """

    phone: str
    """Aliases: Number.

    Group: Buttons and suggested replies. Usage: Map it to the number a call button
    dials (WhatsApp 20 characters). Start a phone call; required for call.
    """

    size: Literal["full", "half", "tall"]
    """Aliases: Webview mode.

    Group: Buttons and suggested replies. Usage: Map it to the RCS webview mode.
    Size the in-chat page; drop it on every other channel.
    """

    url: object
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the address a url button
    opens (WhatsApp up to 2,000 characters with 1 variable at the end; Viber 1,000).
    Open the page; required for url.
    """


class DefinitionStlMessageCardButtonEvent(TypedDict, total=False):
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS create-calendar-event action adds. Save the event to the recipient's calendar; required for calendar.
    """

    end: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's end time.
    Place the event in the calendar; never remove it.
    """

    start: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's start time.
    Place the event in the calendar; never remove it.
    """

    title: Required[str]
    """Aliases: Event title.

    Group: Buttons and suggested replies. Usage: Map it to the event title (RCS up
    to 100 characters). Name the event; never remove it.
    """

    body: str
    """Aliases: Event description.

    Group: Buttons and suggested replies. Usage: Map it to the event description
    (RCS up to 500 characters). Describe the event; a good candidate to remove when
    space is short.
    """


class DefinitionStlMessageCardButtonLocation(TypedDict, total=False):
    latitude: Required[Union[float, str]]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's latitude. Place the
    pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    longitude: Required[Union[float, str]]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's longitude. Place
    the pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    address: str
    """Aliases: Venue address.

    Group: Location and contact. Usage: Map it to the place's address (a Telegram
    venue's address). Describe where the place is; drop it where a channel shows the
    pin only.
    """

    name: str
    """Aliases: Place name, Venue title.

    Group: Location and contact. Usage: Map it to the place's name (a Telegram
    venue's title). Name the place; drop it where a channel shows the pin only.
    """


class DefinitionStlMessageCardButton(TypedDict, total=False):
    label: Required[str]
    """Aliases: Button label.

    Group: Buttons and suggested replies. Usage: Map it to the button's text. Name
    the action; never remove it, and shorten it to the channel's limit (25 on
    WhatsApp and RCS, 30 on Viber).
    """

    type: Required[Literal["reply", "url", "call", "copyCode", "shareLocation", "viewLocation", "calendar", "flow"]]
    """
    Aliases: Quick reply, Suggested reply, Callback (reply); URL button, Open URL,
    Mini App, Web app (url); Phone number, Dial (call); Copy code, Copy-text, Coupon
    code (copyCode); Share location, Request location (shareLocation); View location
    (viewLocation); Create calendar event (calendar); WhatsApp Flow (flow). Group:
    Buttons and suggested replies. Usage: Read it to pick the channel's button kind.
    Do the right thing on tap; drop the button where a channel lacks the kind.
    """

    code: str
    """Aliases: Code.

    Group: Buttons and suggested replies. Usage: Map it to the code a copyCode
    button copies (WhatsApp up to 20 characters). Put the code on the clipboard;
    required for copyCode.
    """

    event: DefinitionStlMessageCardButtonEvent
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS
    create-calendar-event action adds. Save the event to the recipient's calendar;
    required for calendar.
    """

    flow_id: Annotated[str, PropertyInfo(alias="flowId")]
    """Aliases: Flow ID.

    Group: Buttons and suggested replies. Usage: Map it to the flow_id of a WhatsApp
    FLOW button: the id WhatsApp Manager shows for a Flow published on the WhatsApp
    account that sends the template. Open the Flow; required for flow. Only WhatsApp
    shows a flow button; drop it on every other channel.
    """

    location: DefinitionStlMessageCardButtonLocation

    open: Literal["browser", "webview"]
    """Aliases: Webview (webview).

    Group: Buttons and suggested replies. Usage: Map it to the RCS browser or
    webview choice, or a Telegram Mini App for webview. Open the page in a browser
    or inside the chat; where a channel opens a browser only, a good candidate to
    remove.
    """

    payload: str
    """Aliases: Postback data, Callback data.

    Group: Buttons and suggested replies. Usage: Send it back when a reply button is
    tapped (RCS up to 2,048 characters; Telegram 1–64 bytes). Tell the replies
    apart; where a channel sends back the label only, a good candidate to remove.
    """

    phone: str
    """Aliases: Number.

    Group: Buttons and suggested replies. Usage: Map it to the number a call button
    dials (WhatsApp 20 characters). Start a phone call; required for call.
    """

    size: Literal["full", "half", "tall"]
    """Aliases: Webview mode.

    Group: Buttons and suggested replies. Usage: Map it to the RCS webview mode.
    Size the in-chat page; drop it on every other channel.
    """

    url: object
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the address a url button
    opens (WhatsApp up to 2,000 characters with 1 variable at the end; Viber 1,000).
    Open the page; required for url.
    """


class DefinitionStlMessageCardLayout(TypedDict, total=False):
    """Aliases: Card layout.

    Group: Rich card. Usage: Map it to the RCS standalone card's orientation and media height. Arrange the card; drop it on every other channel.
    """

    media_height: Annotated[Literal["short", "medium", "tall"], PropertyInfo(alias="mediaHeight")]
    """Aliases: Media height.

    Group: Rich card. Usage: Map it to the RCS media height (short 112, medium 168,
    tall 264 DP). Size the card's media; drop it elsewhere.
    """

    orientation: Literal["vertical", "horizontal"]
    """Aliases: Card orientation.

    Group: Rich card. Usage: Map it to the RCS card orientation. Put the media above
    or beside the text; drop it elsewhere.
    """


class DefinitionStlMessageCardMedia(TypedDict, total=False):
    type: Required[
        Literal["image", "video", "audio", "document", "animation", "sticker", "voice", "videoNote", "livePhoto"]
    ]
    """
    Aliases: Picture, Photos (image); File (document); GIF (animation); Voice note
    (voice). Group: Media attachments. Usage: Read it to pick the channel's media
    kind. Show the file the right way; where a channel lacks the kind, fall back
    (voice and videoNote to audio and video, livePhoto to image, animation to video)
    or drop the item.
    """

    url: Required[Union[str, object]]
    """Aliases: Media URL.

    Group: Media attachments. Usage: Read it to fetch or upload the file for the
    channel. Point to the file; never remove it. May be a variable alone ({{name}})
    or contain variables, filled per send, so an approved template can send a
    different file each time.
    """

    thumbnail: str
    """Aliases: Thumbnail.

    Group: Media attachments. Usage: Map it to the RCS thumbnail or the Viber video
    thumbnail. Show a preview while the file loads; drop it where a channel makes
    its own.
    """


class DefinitionStlMessageCard(TypedDict, total=False):
    body: str
    """Aliases: Card body.

    Group: Rich card. Usage: Map it to the card text (RCS description 2,000;
    WhatsApp card body 160; Viber content 1,000, 200 recommended). Describe the
    card; shorten it to the channel's limit.
    """

    buttons: Iterable[DefinitionStlMessageCardButton]
    """Aliases: Card buttons, Card suggestions.

    Group: Rich card. Usage: Map each item to a card button (RCS up to 4, WhatsApp
    carousel up to 2). Let the recipient act on this card; past the limit, drop the
    last items.
    """

    layout: DefinitionStlMessageCardLayout
    """Aliases: Card layout.

    Group: Rich card. Usage: Map it to the RCS standalone card's orientation and
    media height. Arrange the card; drop it on every other channel.
    """

    media: DefinitionStlMessageCardMedia

    title: str
    """Aliases: Title, Card title.

    Group: Rich card. Usage: Map it to the card title (RCS 200 characters; Viber
    38). Name the card; a good candidate to fold into the card text where a channel
    has no card title (WhatsApp).
    """


class DefinitionStlMessageCarouselCardButtonEvent(TypedDict, total=False):
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS create-calendar-event action adds. Save the event to the recipient's calendar; required for calendar.
    """

    end: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's end time.
    Place the event in the calendar; never remove it.
    """

    start: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the event's start time.
    Place the event in the calendar; never remove it.
    """

    title: Required[str]
    """Aliases: Event title.

    Group: Buttons and suggested replies. Usage: Map it to the event title (RCS up
    to 100 characters). Name the event; never remove it.
    """

    body: str
    """Aliases: Event description.

    Group: Buttons and suggested replies. Usage: Map it to the event description
    (RCS up to 500 characters). Describe the event; a good candidate to remove when
    space is short.
    """


class DefinitionStlMessageCarouselCardButtonLocation(TypedDict, total=False):
    latitude: Required[Union[float, str]]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's latitude. Place the
    pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    longitude: Required[Union[float, str]]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's longitude. Place
    the pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    address: str
    """Aliases: Venue address.

    Group: Location and contact. Usage: Map it to the place's address (a Telegram
    venue's address). Describe where the place is; drop it where a channel shows the
    pin only.
    """

    name: str
    """Aliases: Place name, Venue title.

    Group: Location and contact. Usage: Map it to the place's name (a Telegram
    venue's title). Name the place; drop it where a channel shows the pin only.
    """


class DefinitionStlMessageCarouselCardButton(TypedDict, total=False):
    label: Required[str]
    """Aliases: Button label.

    Group: Buttons and suggested replies. Usage: Map it to the button's text. Name
    the action; never remove it, and shorten it to the channel's limit (25 on
    WhatsApp and RCS, 30 on Viber).
    """

    type: Required[Literal["reply", "url", "call", "copyCode", "shareLocation", "viewLocation", "calendar", "flow"]]
    """
    Aliases: Quick reply, Suggested reply, Callback (reply); URL button, Open URL,
    Mini App, Web app (url); Phone number, Dial (call); Copy code, Copy-text, Coupon
    code (copyCode); Share location, Request location (shareLocation); View location
    (viewLocation); Create calendar event (calendar); WhatsApp Flow (flow). Group:
    Buttons and suggested replies. Usage: Read it to pick the channel's button kind.
    Do the right thing on tap; drop the button where a channel lacks the kind.
    """

    code: str
    """Aliases: Code.

    Group: Buttons and suggested replies. Usage: Map it to the code a copyCode
    button copies (WhatsApp up to 20 characters). Put the code on the clipboard;
    required for copyCode.
    """

    event: DefinitionStlMessageCarouselCardButtonEvent
    """Aliases: Calendar event.

    Group: Buttons and suggested replies. Usage: Map it to the event an RCS
    create-calendar-event action adds. Save the event to the recipient's calendar;
    required for calendar.
    """

    flow_id: Annotated[str, PropertyInfo(alias="flowId")]
    """Aliases: Flow ID.

    Group: Buttons and suggested replies. Usage: Map it to the flow_id of a WhatsApp
    FLOW button: the id WhatsApp Manager shows for a Flow published on the WhatsApp
    account that sends the template. Open the Flow; required for flow. Only WhatsApp
    shows a flow button; drop it on every other channel.
    """

    location: DefinitionStlMessageCarouselCardButtonLocation

    open: Literal["browser", "webview"]
    """Aliases: Webview (webview).

    Group: Buttons and suggested replies. Usage: Map it to the RCS browser or
    webview choice, or a Telegram Mini App for webview. Open the page in a browser
    or inside the chat; where a channel opens a browser only, a good candidate to
    remove.
    """

    payload: str
    """Aliases: Postback data, Callback data.

    Group: Buttons and suggested replies. Usage: Send it back when a reply button is
    tapped (RCS up to 2,048 characters; Telegram 1–64 bytes). Tell the replies
    apart; where a channel sends back the label only, a good candidate to remove.
    """

    phone: str
    """Aliases: Number.

    Group: Buttons and suggested replies. Usage: Map it to the number a call button
    dials (WhatsApp 20 characters). Start a phone call; required for call.
    """

    size: Literal["full", "half", "tall"]
    """Aliases: Webview mode.

    Group: Buttons and suggested replies. Usage: Map it to the RCS webview mode.
    Size the in-chat page; drop it on every other channel.
    """

    url: object
    """Aliases: none.

    Group: Buttons and suggested replies. Usage: Map it to the address a url button
    opens (WhatsApp up to 2,000 characters with 1 variable at the end; Viber 1,000).
    Open the page; required for url.
    """


class DefinitionStlMessageCarouselCardMedia(TypedDict, total=False):
    type: Required[
        Literal["image", "video", "audio", "document", "animation", "sticker", "voice", "videoNote", "livePhoto"]
    ]
    """
    Aliases: Picture, Photos (image); File (document); GIF (animation); Voice note
    (voice). Group: Media attachments. Usage: Read it to pick the channel's media
    kind. Show the file the right way; where a channel lacks the kind, fall back
    (voice and videoNote to audio and video, livePhoto to image, animation to video)
    or drop the item.
    """

    url: Required[Union[str, object]]
    """Aliases: Media URL.

    Group: Media attachments. Usage: Read it to fetch or upload the file for the
    channel. Point to the file; never remove it. May be a variable alone ({{name}})
    or contain variables, filled per send, so an approved template can send a
    different file each time.
    """

    thumbnail: str
    """Aliases: Thumbnail.

    Group: Media attachments. Usage: Map it to the RCS thumbnail or the Viber video
    thumbnail. Show a preview while the file loads; drop it where a channel makes
    its own.
    """


class DefinitionStlMessageCarouselCard(TypedDict, total=False):
    body: str
    """Aliases: Card body.

    Group: Rich card. Usage: Map it to the card text (RCS description 2,000;
    WhatsApp card body 160; Viber content 1,000, 200 recommended). Describe the
    card; shorten it to the channel's limit.
    """

    buttons: Iterable[DefinitionStlMessageCarouselCardButton]
    """Aliases: Card buttons, Card suggestions.

    Group: Rich card. Usage: Map each item to a card button (RCS up to 4, WhatsApp
    carousel up to 2). Let the recipient act on this card; past the limit, drop the
    last items.
    """

    media: DefinitionStlMessageCarouselCardMedia

    title: str
    """Aliases: Title, Card title.

    Group: Rich card. Usage: Map it to the card title (RCS 200 characters; Viber
    38). Name the card; a good candidate to fold into the card text where a channel
    has no card title (WhatsApp).
    """


class DefinitionStlMessageCarousel(TypedDict, total=False):
    """Aliases: Carousel, Media card carousel, Rich media, Slideshow.

    Group: Carousel. Usage: Map it to the WhatsApp media card carousel, the RCS carousel, the Viber carousel or a Telegram media group or slideshow. Show several cards to swipe through; where a channel has no carousel, a good candidate to cut to its first card or to turn into a list.
    """

    cards: Required[Iterable[DefinitionStlMessageCarouselCard]]
    """Aliases: Cards.

    Group: Carousel. Usage: Map each item to one carousel card, in order. Show one
    swipeable card per item; past a channel's count (Viber 2–5), drop the last
    cards.
    """

    width: Literal["small", "medium"]
    """Aliases: Card width.

    Group: Carousel. Usage: Map it to the RCS carousel card width (small 180 DP,
    medium 296 DP). Size the cards; drop it on every other channel.
    """


class DefinitionStlMessageContact(TypedDict, total=False):
    name: Required[str]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the contact card's name. Name the
    contact; never remove it.
    """

    phone: str
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the contact card's phone number.
    Let the recipient save or call the number; keep it where the channel's card
    takes one.
    """


class DefinitionStlMessageLink(TypedDict, total=False):
    """Aliases: Link preview, Rich link, URL message.

    Group: Other message types. Usage: Map it to an RCS link preview, an Apple rich link or a Viber URL message. Show a web page as a tappable preview; elsewhere a good candidate to simplify into the URL in the body.
    """

    url: Required[str]
    """Aliases: none.

    Group: Other message types. Usage: Map it to the previewed page's address. Open
    the page; never remove it.
    """


class DefinitionStlMessageListSectionItem(TypedDict, total=False):
    id: Required[str]
    """Aliases: none.

    Group: Lists and pickers. Usage: Send it back as the answer when the option is
    picked. Keep it on every channel that has lists.
    """

    title: Required[str]
    """Aliases: Item title.

    Group: Lists and pickers. Usage: Map it to the option's text. Name the option;
    never remove it.
    """

    image: str
    """Aliases: Item image.

    Group: Lists and pickers. Usage: Map it to the Apple list picker item image
    (60×60 pt, 180 px @3x). Show a picture beside the option; drop it on Viber.
    """

    subtitle: str
    """Aliases: Item subtitle.

    Group: Lists and pickers. Usage: Map it to the WhatsApp list row description (72
    characters) or the Apple list picker item subtitle. Add a second line to the
    option; drop it on Viber.
    """


class DefinitionStlMessageListSection(TypedDict, total=False):
    items: Required[Iterable[DefinitionStlMessageListSectionItem]]
    """Aliases: Selectable replies, Items.

    Group: Lists and pickers. Usage: Map each item to one list option. Show the
    options to pick from; past a channel's count (Viber 2–5), drop the last items.
    """

    multiple: bool
    """Aliases: Multi-select.

    Group: Lists and pickers. Usage: Map it to the Apple per-section multi-select
    flag. Let the recipient pick more than one option; where a channel allows one
    pick only, a good candidate to remove.
    """

    title: str
    """Aliases: Section title.

    Group: Lists and pickers. Usage: Map it to the Apple list picker section title.
    Name a group of options; drop it where a channel has no sections.
    """


class DefinitionStlMessageList(TypedDict, total=False):
    """Aliases: List message, List picker.

    Group: Lists and pickers. Usage: Map it to the Viber list message or the Apple list picker; the body is the list's prompt. Let the recipient pick from a menu; elsewhere a good candidate to simplify into reply buttons or numbered lines in the body.
    """

    sections: Required[Iterable[DefinitionStlMessageListSection]]
    """Aliases: Sections.

    Group: Lists and pickers. Usage: Map each item to an Apple list picker section;
    Viber takes one section. Group the options; merge them into one section where a
    channel has no sections.
    """


class DefinitionStlMessageLocation(TypedDict, total=False):
    latitude: Required[Union[float, str]]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's latitude. Place the
    pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    longitude: Required[Union[float, str]]
    """Aliases: none.

    Group: Location and contact. Usage: Map it to the location's longitude. Place
    the pin; never remove it. May be a variable ({{name}}) filled with a number per
    send.
    """

    address: str
    """Aliases: Venue address.

    Group: Location and contact. Usage: Map it to the place's address (a Telegram
    venue's address). Describe where the place is; drop it where a channel shows the
    pin only.
    """

    name: str
    """Aliases: Place name, Venue title.

    Group: Location and contact. Usage: Map it to the place's name (a Telegram
    venue's title). Name the place; drop it where a channel shows the pin only.
    """


class DefinitionStlMessageMedia(TypedDict, total=False):
    type: Required[
        Literal["image", "video", "audio", "document", "animation", "sticker", "voice", "videoNote", "livePhoto"]
    ]
    """
    Aliases: Picture, Photos (image); File (document); GIF (animation); Voice note
    (voice). Group: Media attachments. Usage: Read it to pick the channel's media
    kind. Show the file the right way; where a channel lacks the kind, fall back
    (voice and videoNote to audio and video, livePhoto to image, animation to video)
    or drop the item.
    """

    url: Required[Union[str, object]]
    """Aliases: Media URL.

    Group: Media attachments. Usage: Read it to fetch or upload the file for the
    channel. Point to the file; never remove it. May be a variable alone ({{name}})
    or contain variables, filled per send, so an approved template can send a
    different file each time.
    """

    thumbnail: str
    """Aliases: Thumbnail.

    Group: Media attachments. Usage: Map it to the RCS thumbnail or the Viber video
    thumbnail. Show a preview while the file loads; drop it where a channel makes
    its own.
    """


class DefinitionStlMessageOffer(TypedDict, total=False):
    """Aliases: Limited-time offer.

    Group: Commerce and offers. Usage: Map it to the WhatsApp limited-time offer's expiry date and countdown timer; elsewhere write the expiry as a date in the body. Show how long an offer lasts; elsewhere a good candidate to simplify into a date in the body.
    """

    countdown: bool
    """Aliases: Countdown timer.

    Group: Commerce and offers. Usage: Map it to the offer's countdown timer
    (WhatsApp's has_expiration). Show the time left; false shows no expiry, and an
    offer without a countdown may leave out expiry.
    """

    expiry: Union[str, object]
    """Aliases: Expiry date.

    Group: Commerce and offers. Usage: Map it to the offer's expiry date. Say when
    the offer ends. May be a variable ({{name}}) filled with an ISO 8601 date-time
    per send. Required unless countdown is false.
    """


class DefinitionStlMessageTemplateVariables(TypedDict, total=False):
    example: Required[str]
    """Aliases: Sample value.

    Group: Approved templates and free-form messages. Usage: Send it as the
    variable's sample for template review, and show it in previews. Not needed on
    free-form channels.
    """

    default: str
    """Aliases: Fallback value, Saved value.

    Group: Approved templates and free-form messages. Usage: Fill the variable with
    it when a send gives no value, so the variable is optional; a send that gives
    one overrides it. Leave it out to make every send give a value.
    """

    pattern: str
    """Aliases: Format, Validation, Regex.

    Group: Approved templates and free-form messages. Usage: Refuse a send whose
    value for the variable does not match this regular expression, which is not
    anchored: write ^ and $ to match the whole value. The example and the default
    must match it. Only for a variable standing for text; a file's address, a
    coordinate or a date-time has its own format.
    """


class DefinitionStlMessageTemplate(TypedDict, total=False):
    """Aliases: Message template, Templates.

    Group: Approved templates and free-form messages. Usage: Map it to the channel's template object where one exists (WhatsApp; Viber in Russia, Ukraine and Belarus) to submit for approval; free-form channels read only its variables. Leave it out for a free-form message.
    """

    category: Literal["marketing", "utility", "authentication"]
    """Aliases: Template category.

    Group: Approved templates and free-form messages. Usage: Map it to the template
    category for review, and check category-only features against it (a carousel is
    marketing only; a location header is utility and marketing only). Drop it on
    free-form channels.
    """

    name: str
    """Aliases: Template name.

    Group: Approved templates and free-form messages. Usage: Map it to the template
    name when submitting for approval. Not used on free-form channels; drop it
    there.
    """

    variables: Dict[str, DefinitionStlMessageTemplateVariables]
    """Aliases: Variables.

    Group: Approved templates and free-form messages. Usage: Read it to find each
    {{name}} in the text and its example value; send the examples for template
    review and fill the real values at send time. Keep it on every channel that
    sends personalized text.
    """


class DefinitionStlMessage(TypedDict, total=False):
    """One message written in STL.

    Shared properties work on every channel that has the feature; x_<channel> blocks hold features only one channel has. Channel limits live in the descriptions, not in the shared properties, because they differ per channel. Extension blocks do encode their channel's limits.
    """

    body: Required[str]
    """Aliases: Body, SMS body, Text, Caption, Content, Description, Prompt, Paragraph.

    Group: Text and length limits. Usage: Map it to the channel's main text field
    (body, text, caption, card description or list prompt). Show the main message
    text; every channel supports it, so never remove it.
    """

    stl_version: Required[Annotated[Literal["1.0"], PropertyInfo(alias="stlVersion")]]
    """Aliases: none.

    Group: none (document). Usage: Read it first to choose the parsing rules for the
    rest of the message. Never remove it.
    """

    auth: DefinitionStlMessageAuth
    """Aliases: Authentication template.

    Group: Payments and authentication. Usage: Map it to the WhatsApp authentication
    template or an RCS one-time code read by the SMS Retriever API. Give the
    recipient a one-time code; where a channel has no code feature, a good candidate
    to fall back to a code in the body.
    """

    buttons: Iterable[DefinitionStlMessageButton]
    """Aliases: Buttons, Suggestions, Suggested actions, Keyboards, CTA.

    Group: Buttons and suggested replies. Usage: Map each item to the channel's
    buttons, suggestions, keyboard or quick replies. Let the recipient reply or act
    in one tap; past a channel's limit, drop the last items first. Where a channel
    lacks a type, put its link, number or code in the body, or drop it.
    """

    card: DefinitionStlMessageCard

    carousel: DefinitionStlMessageCarousel
    """Aliases: Carousel, Media card carousel, Rich media, Slideshow.

    Group: Carousel. Usage: Map it to the WhatsApp media card carousel, the RCS
    carousel, the Viber carousel or a Telegram media group or slideshow. Show
    several cards to swipe through; where a channel has no carousel, a good
    candidate to cut to its first card or to turn into a list.
    """

    contact: DefinitionStlMessageContact

    footer: str
    """Aliases: Footer.

    Group: Footer. Usage: Map it to the WhatsApp footer. Show a short static note
    under the body; a good candidate for removal, or for folding into the body,
    elsewhere.
    """

    format: Literal["plain", "markdown"]
    """Aliases: Formatting; Markdown (markdown).

    Group: Text formatting. Usage: Read it to turn STL marks in the text into the
    channel's markup. Where a channel has no formatting, strip the marks and keep
    the words; a good candidate to simplify to plain.
    """

    header: str
    """Aliases: Header, Bubble title.

    Group: Header. Usage: Map it to the WhatsApp text header, the RCS card title, or
    the Apple bubble title (on a text message, its bold subject). Show a short title
    above the body; a good candidate to fold into the first line of the body where a
    channel has no header.
    """

    link: DefinitionStlMessageLink
    """Aliases: Link preview, Rich link, URL message.

    Group: Other message types. Usage: Map it to an RCS link preview, an Apple rich
    link or a Viber URL message. Show a web page as a tappable preview; elsewhere a
    good candidate to simplify into the URL in the body.
    """

    list: DefinitionStlMessageList
    """Aliases: List message, List picker.

    Group: Lists and pickers. Usage: Map it to the Viber list message or the Apple
    list picker; the body is the list's prompt. Let the recipient pick from a menu;
    elsewhere a good candidate to simplify into reply buttons or numbered lines in
    the body.
    """

    location: DefinitionStlMessageLocation

    media: Iterable[DefinitionStlMessageMedia]
    """Aliases: Media, Attachments, Header media, Media group.

    Group: Media attachments. Usage: Map each item to the channel's media field
    (header media, attachment, picture, file, or a Telegram media group). Show files
    with the message; where a channel takes fewer items, send the rest as messages
    of their own or drop them.
    """

    offer: DefinitionStlMessageOffer
    """Aliases: Limited-time offer.

    Group: Commerce and offers. Usage: Map it to the WhatsApp limited-time offer's
    expiry date and countdown timer; elsewhere write the expiry as a date in the
    body. Show how long an offer lasts; elsewhere a good candidate to simplify into
    a date in the body.
    """

    subject: str
    """Aliases: Subject, MMS subject.

    Group: Header. Usage: Map it to the MMS subject line. Show a short line above
    the message where the channel has a subject; channels without one ignore it, so
    never fold it into the body.
    """

    template: DefinitionStlMessageTemplate
    """Aliases: Message template, Templates.

    Group: Approved templates and free-form messages. Usage: Map it to the channel's
    template object where one exists (WhatsApp; Viber in Russia, Ukraine and
    Belarus) to submit for approval; free-form channels read only its variables.
    Leave it out for a free-form message.
    """


Definition: TypeAlias = Union[TemplateDefinitionParam, DefinitionStlMessage]
