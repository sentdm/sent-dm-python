# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Optional

from .._models import BaseModel
from .compliance_setup_step import ComplianceSetupStep

__all__ = ["ComplianceRequirements"]


class ComplianceRequirements(BaseModel):
    """
    Everything a market expects of a sender, for one channel, country and sender type.
    """

    channel: Optional[str] = None
    """Channel the requirements apply to — sms, whatsapp or rcs.

    Echoed so the document says which channel it describes. It always described one:
    setup's last step is a specific channel path, and every type is an SMS sender
    type — but a caller reading the payload had to infer that from the path to know
    it.
    """

    country: Optional[str] = None
    """ISO 3166-1 alpha-2 country the requirements apply to."""

    required: Optional[bool] = None
    """
    True when the requirements list is nonempty, even if every entry is optional.
    Supply answers in a compliance object keyed by requirement name.
    """

    requirements: Optional[List["ComplianceRequirement"]] = None
    """Values to supply in compliance.

    Empty when the market demands nothing. Values Sent supplies on your behalf are
    never listed, and neither are ones it derives from what you send.
    """

    sender_id_pattern: Optional[str] = None
    """
    Pattern the sender's own value must match, where the market dictates one —
    alphanumeric sender ids and short codes. Null when the value is
    carrier-assigned.
    """

    setup: Optional[List[ComplianceSetupStep]] = None
    """One channel step.

    Fill in the required values and POST to /v3/channels/sms. Include brand identity
    under compliance.brand in the same request when needed.
    """

    type: Optional[str] = None
    """Sender type the requirements apply to.

    Non-nullable while sms is the only channel answered here, because it is the only
    channel whose senders have a type — the day another one is answered, this
    becomes nullable along with it. Not nullable in advance: nothing can emit null
    today, and publishing a shape the API never sends is the same mistake as
    publishing a field it does not have.
    """


from .compliance_requirement import ComplianceRequirement
