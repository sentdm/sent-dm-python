# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

from typing import Optional

__all__ = ["VoiceAgentSecret"]

class VoiceAgentSecret(BaseModel):
    """A freshly rotated signing secret."""
    signing_secret: Optional[str] = None
    """The new whsec\\__ secret.

    The previous one stopped signing the moment this was returned. Shown once.
    """