# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from .._models import BaseModel

__all__ = ["ContactResponse"]


class ContactResponse(BaseModel):
    """
    Contact response for v3 API
    Uses snake_case for JSON property names
    """

    id: Optional[str] = None
    """Unique identifier for the contact"""

    available_channels: Optional[str] = None
    """Comma-separated list of available messaging channels (e.g., "sms,whatsapp")"""

    country_code: Optional[str] = None
    """Country calling code (e.g., 1 for US/Canada)"""

    created_at: Optional[datetime] = None
    """When the contact was created"""

    created_by_agent_id: Optional[str] = None
    """
    The agent that created this contact, or null when no agent is recorded, which
    includes every contact from before this was recorded. Read-only.
    """

    customer_id: Optional[str] = None
    """Which customer owns this — the key's own, or the profile named in x-profile-id.

    Says whose resource this is, which the resource's own id does not.
    """

    default_channel: Optional[str] = None
    """Default messaging channel to use (e.g., "sms" or "whatsapp")"""

    format_e164: Optional[str] = None
    """Phone number in E.164 format (e.g., +1234567890)"""

    format_international: Optional[str] = None
    """Phone number in international format (e.g., +1 234-567-890)"""

    format_national: Optional[str] = None
    """Phone number in national format (e.g., (234) 567-890)"""

    format_rfc: Optional[str] = None
    """Phone number in RFC 3966 format (e.g., tel:+1-234-567-890)"""

    is_inherited: Optional[bool] = None
    """Always false.

    Contacts are no longer shared or inherited between sender profiles — a profile
    sees only the contacts it owns. Retained so existing v3 clients reading
    is_inherited keep deserializing; it carries no information.
    """

    opt_out: Optional[bool] = None
    """Whether the contact has opted out of messaging.

    Single source of truth — opt-out is per-contact, not per-channel.
    """

    phone_number: Optional[str] = None
    """Stored numbers contain digits without the leading plus.

    Use format_e164 for the plus-prefixed number. Sandbox creation echoes the
    supplied number and sandbox updates use a sample number.
    """

    region_code: Optional[str] = None
    """ISO 3166-1 alpha-2 country code (e.g., US, CA, GB)"""

    updated_at: Optional[datetime] = None
    """When the contact was last updated"""
