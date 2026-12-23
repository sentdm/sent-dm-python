# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict, Required

__all__ = ["RcsAddressParam"]

class RcsAddressParam(TypedDict, total=False):
    """The registered address of the company behind the agent."""
    city: Required[str]

    country: Required[str]

    postal_code: Required[str]

    state: Required[str]

    street: Required[str]