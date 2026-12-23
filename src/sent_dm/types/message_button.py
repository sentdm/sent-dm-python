# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional
from typing_extensions import TypeAlias

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "MessageButton",
    "Event",
    "EventSentDmServicesCommonEntitiesMessageButtonEvent",
    "Location",
    "LocationSentDmServicesCommonEntitiesMessageButtonLocation",
]


class EventSentDmServicesCommonEntitiesMessageButtonEvent(BaseModel):
    """
    The event a calendar button adds: title, start and end as ISO 8601 date-times, and a description.
    """

    description: Optional[str] = None

    end: Optional[str] = None

    start: Optional[str] = None

    title: Optional[str] = None


Event: TypeAlias = Union[EventSentDmServicesCommonEntitiesMessageButtonEvent, Optional[object], None]


class LocationSentDmServicesCommonEntitiesMessageButtonLocation(BaseModel):
    """
    The place a view_location button shows: its coordinates, and the label on the pin.
    """

    label: Optional[str] = None

    latitude: Optional[str] = None

    longitude: Optional[str] = None


Location: TypeAlias = Union[LocationSentDmServicesCommonEntitiesMessageButtonLocation, Optional[object], None]


class MessageButton(BaseModel):
    event: Optional[Event] = None
    """
    A calendar button's event, which RCS adds to the phone's calendar; null on every
    other button.
    """

    location: Optional[Location] = None
    """
    A view_location button's place, which RCS opens in the phone's maps app; null on
    every other button.
    """

    postback_data: Optional[str] = FieldInfo(alias="postbackData", default=None)

    text: Optional[str] = None

    type: Optional[str] = None

    value: Optional[str] = None

    webview: Optional[str] = None
    """
    A url button whose page RCS opens inside the chat: FULL, HALF or TALL, as Google
    names the sizes. Null opens it in the browser.
    """
