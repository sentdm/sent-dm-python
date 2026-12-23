# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict, Annotated

from typing import Optional

from .call_participant_target_param import CallParticipantTargetParam

from ...._utils import PropertyInfo

__all__ = ["ParticipantAddParams"]

class ParticipantAddParams(TypedDict, total=False):
    caller_id: Optional[str]
    """The number shown to a phone participant as the caller, in E.164 format.

    Must be one of your numbers. The call's owning number when omitted
    """

    sandbox: bool
    """Set to true to simulate this change.

    Validation can read live data. Rate limits and replay handling still apply.
    """

    to: CallParticipantTargetParam
    """A participant to add to a call"""

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]