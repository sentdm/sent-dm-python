# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

from typing import Optional, List

__all__ = ["VoiceAgentLimits"]

class VoiceAgentLimits(BaseModel):
    allowed_countries: Optional[List[str]] = None

    max_call_seconds: Optional[int] = None

    max_concurrent_calls: Optional[int] = None