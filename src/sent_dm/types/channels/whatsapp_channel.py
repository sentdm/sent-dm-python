# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["WhatsappChannel"]


class WhatsappChannel(BaseModel):
    """Local WhatsApp status.

    An active row is ACTIVE. Otherwise, a missing account or
                phone number ID means ACTION_NEEDED, and having both means PROVISIONING.
    """

    owner_business_id: Optional[str] = None
    """Owner business from the organization's shared-account listing."""

    phone_number_id: Optional[str] = None
    """
    The Meta phone-number id the profile sends from, or null when the account is
    connected but no number has been named yet. Select a number to resolve
    ACTION_NEEDED.
    """

    reason: Optional[str] = None
    """A sentence for reason_code, saying what to do where it is yours.

    Omitted while ACTIVE.
    """

    reason_code: Optional[str] = None
    """
    Why the account is not ACTIVE, as a stable code: an ErrorCodes CHANNEL_xxx value
    such as CHANNEL_001 (something you owe) or CHANNEL_009 (under review). Switch on
    this rather than on reason. Omitted while ACTIVE. Read-only; when nothing more
    specific is known it is the generic reason for the status.
    """

    sender_id: Optional[str] = None
    """The WhatsApp sender's UUID, usable in agent channels.sender_ids.

    Omitted where nothing is stored yet, as in a sandbox answer.
    """

    solution_id: Optional[str] = None
    """The organization's recorded solution for a shared account.

    Null for its own account.
    """

    status: Optional[Literal["PROVISIONING", "ACTION_NEEDED", "PENDING_REVIEW", "ACTIVE", "INACTIVE"]] = None
    """Read-only.

    Never carries a token — the row holds that and it is not returned. ACTION_NEEDED
    when no account is connected or the account has no phone number: both are yours
    to do.

    - `PROVISIONING` - We are working on it and there is nothing for you to do — a
      number is being procured, or a registration is being assembled. Minutes to
      hours.
    - `ACTION_NEEDED` - **Waiting on you.** Something the market asks for has not
      been supplied, a regulator rejected what was, or we have asked you to correct
      and resubmit your identity data. Nothing progresses until you act. For an SMS
      market, `GET /v3/channels/sms/{country}/{type}` names what it wants and
      `PATCH` on the same path supplies it — compliance values, documents and
      numbers alike.
    - `PENDING_REVIEW` - Legacy value retained for compatibility.
    - `ACTIVE` - Can carry traffic now. A channel a sender profile runs on its
      organization's reads `ACTIVE` too — it sends, which is what the field is
      about.
    - `INACTIVE` - Legacy value retained for compatibility.
    """

    waba_id: Optional[str] = None
