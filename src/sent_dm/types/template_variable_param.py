# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict, Required, TypeAliasType, TypeAlias

from typing import Union

__all__ = ["TemplateVariableParam", "UnionMember0", "UnionMember1", "UnionMember2"]

class UnionMember0(TypedDict, total=False):
    props: Required[object]

    type: Required[Literal["variable"]]

    id: int
    """
    The variable's index, and the number its {{index:variable}} placeholder refers
    to.

    Omitting it is only safe for a section holding a single variable. The field is a
    non-nullable int, so every variable that leaves it out defaults to 0, and a
    section with two such variables is refused by the unique-id rule ("variables
    must have unique IDs"). Number them from 0 in the order they appear.
    """

    name: str
    """
    The variable's name, and the key callers use for it in a send request's
    parameters object. Must start with a letter and hold only letters, digits and
    underscores.
    """

class UnionMember1(TypedDict, total=False):
    props: Required[object]

    type: Required[Literal["link"]]

    id: int
    """
    The variable's index, and the number its {{index:variable}} placeholder refers
    to.

    Omitting it is only safe for a section holding a single variable. The field is a
    non-nullable int, so every variable that leaves it out defaults to 0, and a
    section with two such variables is refused by the unique-id rule ("variables
    must have unique IDs"). Number them from 0 in the order they appear.
    """

    name: str
    """
    The variable's name, and the key callers use for it in a send request's
    parameters object. Must start with a letter and hold only letters, digits and
    underscores.
    """

class UnionMember2(TypedDict, total=False):
    props: Required[object]

    type: Required[Literal["media"]]

    id: int
    """
    The variable's index, and the number its {{index:variable}} placeholder refers
    to.

    Omitting it is only safe for a section holding a single variable. The field is a
    non-nullable int, so every variable that leaves it out defaults to 0, and a
    section with two such variables is refused by the unique-id rule ("variables
    must have unique IDs"). Number them from 0 in the order they appear.
    """

    name: str
    """
    The variable's name, and the key callers use for it in a send request's
    parameters object. Must start with a letter and hold only letters, digits and
    underscores.
    """

TemplateVariableParam: TypeAlias = Union[UnionMember0, UnionMember1, UnionMember2]