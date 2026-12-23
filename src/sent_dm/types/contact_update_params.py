# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict, Annotated

from typing import Optional

from .._utils import PropertyInfo

__all__ = ["ContactUpdateParams"]

class ContactUpdateParams(TypedDict, total=False):
    default_channel: Optional[str]
    """Default messaging channel, such as sms, whatsapp or rcs.

    The channel must be available for this contact.
    """

    opt_out: Optional[bool]
    """Whether the contact has opted out of messaging.

    Single source of truth — opt-out is per-contact, not per-channel.
    """

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]