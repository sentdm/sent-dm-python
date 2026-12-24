# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["RcsAddressParam"]


class RcsAddressParam(TypedDict, total=False):
    """For a new application supply street, city, state, postal_code and country.

    Older records may omit address fields.
    """

    city: Optional[str]

    country: Optional[str]

    postal_code: Optional[str]

    state: Optional[str]

    street: Optional[str]
