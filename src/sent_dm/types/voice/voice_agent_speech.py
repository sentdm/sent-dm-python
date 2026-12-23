# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

from typing import Optional

__all__ = ["VoiceAgentSpeech"]

class VoiceAgentSpeech(BaseModel):
    language: Optional[str] = None

    setting: Optional[str] = None

    voice: Optional[str] = None