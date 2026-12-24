# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ..._utils import PropertyInfo
from ..mutation_request_param import MutationRequestParam

__all__ = ["VoiceCreateParams", "Body"]


class VoiceCreateParams(TypedDict, total=False):
    body: Required[Body]
    """Turns phone calls on for a number: one you already hold, or a new one.

    Voice is per number the way SMS is per market: each number you hold can carry
    calls on its own, and each has its own callback URL, where Sent asks what to do
    with every call on it, or a voice agent that answers calls to it. The first
    number you turn voice on for becomes the line app-originated calls are placed
    from when a voice token names no number.

    Send number to add calls to a number you already hold, or leave it out to be
    given a new US number — optionally in a particular area_code. The two are
    alternatives, not a pair.
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]


class Body(MutationRequestParam, total=False):
    """
    Turns phone calls on for a number: one you already hold, or a new one.

    Voice is per number the way SMS is per market: each number you hold can carry calls on its own,
    and each has its own callback URL, where Sent asks what to do with every call on it, or a voice agent
    that answers calls to it. The first number you turn voice on for becomes the line app-originated calls
    are placed from when a voice token names no number.

    Send number to add calls to a number you already hold, or leave it out to be given a new
    US number — optionally in a particular area_code. The two are alternatives, not a pair.
    """

    pass
