# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

from typing import Optional

__all__ = ["VoiceAgentTranscripts"]

class VoiceAgentTranscripts(BaseModel):
    retention_days: Optional[int] = None

    store: Optional[bool] = None