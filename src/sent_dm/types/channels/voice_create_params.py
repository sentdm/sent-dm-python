# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["VoiceCreateParams"]


class VoiceCreateParams(TypedDict, total=False):
    agent_id: Optional[str]
    """
    One of your voice agents (GET /v3/voice/agents), such as
    agent_9f2ab000-0000-4000-8000-000000000001, to answer calls to this number. It
    wins over callback_url for calls to the number, and both may be sent; calls your
    app places from the number still follow your app. Send it instead of
    callback_url for a number only an agent answers.
    """

    area_code: Optional[str]
    """The US area code a new number should be in, as 212.

    Only for a request that leaves number out — sending both says two different
    things about which number to use, and is refused. Omit it too and the number
    comes from anywhere in the country.
    """

    callback_url: Optional[str]
    """
    Where Sent asks what to do with each call on this number: an absolute HTTP or
    HTTPS URL on a public host. A signed question is POSTed here when a call arrives
    or a caller presses a key, and the answer decides the call. Every question is
    signed with the callback_secret the response returns, the same way your webhooks
    are signed. Turning the number on again with a different URL replaces it and
    keeps the secret. Required unless agent_id is sent.
    """

    default_for_app_calls: Optional[bool]
    """
    Make this the line app-originated calls are placed from when a voice token names
    no number. Omit it and your first voice number takes that role; a later one
    leaves it where it is.
    """

    number: Optional[str]
    """One of your phone numbers, in E.164 format.

    Leave the field out entirely to be given a new one instead; sending it empty is
    a refused request rather than a request for a new number. A new number carries
    calls only, with no SMS campaign: to call and text from one number, get it on
    one of your campaigns with POST /v3/channels/sms/US/TEN_DLC/numbers first and
    send it here once it has a sender_value.
    """

    sandbox: bool
    """
    Sandbox flag - when true, the operation is simulated without side effects Useful
    for testing integrations without actual execution
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]
