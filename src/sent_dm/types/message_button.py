# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["MessageButton", "Event", "Location"]


class Event(BaseModel):
    """
    The event a calendar button adds: title, start and end as ISO 8601 date-times, and a description.
    """

    description: Optional[str] = None

    end: Optional[str] = None

    start: Optional[str] = None

    title: Optional[str] = None


class Location(BaseModel):
    """
    The place a view_location button shows: its coordinates, and the label on the pin.
    """

    label: Optional[str] = None

    latitude: Optional[str] = None

    longitude: Optional[str] = None


class MessageButton(BaseModel):
    event: Optional[Event] = None
    """
    The event a calendar button adds: title, start and end as ISO 8601 date-times,
    and a description.
    """

    location: Optional[Location] = None
    """
    The place a view_location button shows: its coordinates, and the label on the
    pin.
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
