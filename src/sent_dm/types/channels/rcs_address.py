# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["RcsAddress"]

class RcsAddress(BaseModel):
    """The registered address of the company behind the agent."""
    city: str

    country: str

    postal_code: str

    state: str

    street: str