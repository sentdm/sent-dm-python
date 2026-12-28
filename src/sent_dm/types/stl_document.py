# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Union, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel
from .stl_list import StlList

__all__ = [
    "StlDocument",
    "Auth",
    "AuthApp",
    "Button",
    "ButtonEvent",
    "ButtonLocation",
    "Card",
    "CardButton",
    "CardButtonEvent",
    "CardButtonLocation",
    "CardLayout",
    "CardMedia",
    "Carousel",
    "CarouselCard",
    "CarouselCardButton",
    "CarouselCardButtonEvent",
    "CarouselCardButtonLocation",
    "CarouselCardMedia",
    "Contact",
    "Link",
    "Location",
    "Media",
    "Offer",
    "Template",
    "TemplateVariables",
]


class AuthApp(BaseModel):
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


class Auth(BaseModel):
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

    apps: Optional[List[AuthApp]] = None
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


class ButtonEvent(BaseModel):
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


class ButtonLocation(BaseModel):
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


class Button(BaseModel):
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

    event: Optional[ButtonEvent] = None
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

    location: Optional[ButtonLocation] = None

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


class CardButtonEvent(BaseModel):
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


class CardButtonLocation(BaseModel):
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


class CardButton(BaseModel):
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

    event: Optional[CardButtonEvent] = None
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

    location: Optional[CardButtonLocation] = None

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


class CardLayout(BaseModel):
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


class CardMedia(BaseModel):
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


class Card(BaseModel):
    body: Optional[str] = None
    """Aliases: Card body.

    Group: Rich card. Usage: Map it to the card text (RCS description 2,000;
    WhatsApp card body 160; Viber content 1,000, 200 recommended). Describe the
    card; shorten it to the channel's limit.
    """

    buttons: Optional[List[CardButton]] = None
    """Aliases: Card buttons, Card suggestions.

    Group: Rich card. Usage: Map each item to a card button (RCS up to 4, WhatsApp
    carousel up to 2). Let the recipient act on this card; past the limit, drop the
    last items.
    """

    layout: Optional[CardLayout] = None
    """Aliases: Card layout.

    Group: Rich card. Usage: Map it to the RCS standalone card's orientation and
    media height. Arrange the card; drop it on every other channel.
    """

    media: Optional[CardMedia] = None

    title: Optional[str] = None
    """Aliases: Title, Card title.

    Group: Rich card. Usage: Map it to the card title (RCS 200 characters; Viber
    38). Name the card; a good candidate to fold into the card text where a channel
    has no card title (WhatsApp).
    """


class CarouselCardButtonEvent(BaseModel):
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


class CarouselCardButtonLocation(BaseModel):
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


class CarouselCardButton(BaseModel):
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

    event: Optional[CarouselCardButtonEvent] = None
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

    location: Optional[CarouselCardButtonLocation] = None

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


class CarouselCardMedia(BaseModel):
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


class CarouselCard(BaseModel):
    body: Optional[str] = None
    """Aliases: Card body.

    Group: Rich card. Usage: Map it to the card text (RCS description 2,000;
    WhatsApp card body 160; Viber content 1,000, 200 recommended). Describe the
    card; shorten it to the channel's limit.
    """

    buttons: Optional[List[CarouselCardButton]] = None
    """Aliases: Card buttons, Card suggestions.

    Group: Rich card. Usage: Map each item to a card button (RCS up to 4, WhatsApp
    carousel up to 2). Let the recipient act on this card; past the limit, drop the
    last items.
    """

    media: Optional[CarouselCardMedia] = None

    title: Optional[str] = None
    """Aliases: Title, Card title.

    Group: Rich card. Usage: Map it to the card title (RCS 200 characters; Viber
    38). Name the card; a good candidate to fold into the card text where a channel
    has no card title (WhatsApp).
    """


class Carousel(BaseModel):
    """Aliases: Carousel, Media card carousel, Rich media, Slideshow.

    Group: Carousel. Usage: Map it to the WhatsApp media card carousel, the RCS carousel, the Viber carousel or a Telegram media group or slideshow. Show several cards to swipe through; where a channel has no carousel, a good candidate to cut to its first card or to turn into a list.
    """

    cards: List[CarouselCard]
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


class Contact(BaseModel):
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


class Link(BaseModel):
    """Aliases: Link preview, Rich link, URL message.

    Group: Other message types. Usage: Map it to an RCS link preview, an Apple rich link or a Viber URL message. Show a web page as a tappable preview; elsewhere a good candidate to simplify into the URL in the body.
    """

    url: str
    """Aliases: none.

    Group: Other message types. Usage: Map it to the previewed page's address. Open
    the page; never remove it.
    """


class Location(BaseModel):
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


class Media(BaseModel):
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


class Offer(BaseModel):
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


class TemplateVariables(BaseModel):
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


class Template(BaseModel):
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

    variables: Optional[Dict[str, TemplateVariables]] = None
    """Aliases: Variables.

    Group: Approved templates and free-form messages. Usage: Read it to find each
    {{name}} in the text and its example value; send the examples for template
    review and fill the real values at send time. Keep it on every channel that
    sends personalized text.
    """


class StlDocument(BaseModel):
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

    auth: Optional[Auth] = None
    """Aliases: Authentication template.

    Group: Payments and authentication. Usage: Map it to the WhatsApp authentication
    template or an RCS one-time code read by the SMS Retriever API. Give the
    recipient a one-time code; where a channel has no code feature, a good candidate
    to fall back to a code in the body.
    """

    buttons: Optional[List[Button]] = None
    """Aliases: Buttons, Suggestions, Suggested actions, Keyboards, CTA.

    Group: Buttons and suggested replies. Usage: Map each item to the channel's
    buttons, suggestions, keyboard or quick replies. Let the recipient reply or act
    in one tap; past a channel's limit, drop the last items first. Where a channel
    lacks a type, put its link, number or code in the body, or drop it.
    """

    card: Optional[Card] = None

    carousel: Optional[Carousel] = None
    """Aliases: Carousel, Media card carousel, Rich media, Slideshow.

    Group: Carousel. Usage: Map it to the WhatsApp media card carousel, the RCS
    carousel, the Viber carousel or a Telegram media group or slideshow. Show
    several cards to swipe through; where a channel has no carousel, a good
    candidate to cut to its first card or to turn into a list.
    """

    contact: Optional[Contact] = None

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

    link: Optional[Link] = None
    """Aliases: Link preview, Rich link, URL message.

    Group: Other message types. Usage: Map it to an RCS link preview, an Apple rich
    link or a Viber URL message. Show a web page as a tappable preview; elsewhere a
    good candidate to simplify into the URL in the body.
    """

    list: Optional[StlList] = None
    """Aliases: List message, List picker.

    Group: Lists and pickers. Usage: Map it to the Viber list message or the Apple
    list picker; the body is the list's prompt. Let the recipient pick from a menu;
    elsewhere a good candidate to simplify into reply buttons or numbered lines in
    the body.
    """

    location: Optional[Location] = None

    media: Optional[List[Media]] = None
    """Aliases: Media, Attachments, Header media, Media group.

    Group: Media attachments. Usage: Map each item to the channel's media field
    (header media, attachment, picture, file, or a Telegram media group). Show files
    with the message; where a channel takes fewer items, send the rest as messages
    of their own or drop them.
    """

    offer: Optional[Offer] = None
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

    template: Optional[Template] = None
    """Aliases: Message template, Templates.

    Group: Approved templates and free-form messages. Usage: Map it to the channel's
    template object where one exists (WhatsApp; Viber in Russia, Ukraine and
    Belarus) to submit for approval; free-form channels read only its variables.
    Leave it out for a free-form message.
    """
