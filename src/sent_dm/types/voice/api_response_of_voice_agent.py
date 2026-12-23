# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel
from ..api_meta import APIMeta
from .voice_agent import VoiceAgent
from ..error_detail import ErrorDetail

__all__ = ["APIResponseOfVoiceAgent"]


class APIResponseOfVoiceAgent(BaseModel):
    """Standard API response envelope for all v3 endpoints"""

    data: Optional[VoiceAgent] = None
    """A voice agent with defaults filled in and its signing secret on create only.

    Shared by /v3/voice/agents and on the admin API the dashboard uses, so the two
    cannot drift.
    """

    error: Optional[ErrorDetail] = None
    """Error information"""

    meta: Optional[APIMeta] = None
    """Request and response metadata"""

    success: Optional[bool] = None
    """Indicates whether the request was successful"""
