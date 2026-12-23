# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict, TypeAliasType, TypeAlias

from typing import Union

__all__ = ["CallParticipantTargetParam", "UnionMember0", "UnionMember1"]

class UnionMember0(TypedDict, total=False):
    kind: Literal["number"]

    value: str
    """For user, an identity matching ^[A-Za-z0-9_-]{1,200}$.

    For number, an E.164 phone number.
    """

class UnionMember1(TypedDict, total=False):
    kind: Literal["user", "number"]
    """user for one of your app users, number for a phone number"""

    value: str

CallParticipantTargetParam: TypeAlias = Union[UnionMember0, UnionMember1]