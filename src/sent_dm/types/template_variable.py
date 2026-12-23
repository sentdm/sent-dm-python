# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional

from .._models import BaseModel

from typing_extensions import Literal, TypeAliasType, TypeAlias

__all__ = ["TemplateVariable", "UnionMember0", "UnionMember1", "UnionMember2"]

class UnionMember0(BaseModel):
    props: object

    type: Literal["variable"]

    id: Optional[int] = None
    """
    The variable's index, and the number its {{index:variable}} placeholder refers
    to.

    Omitting it is only safe for a section holding a single variable. The field is a
    non-nullable int, so every variable that leaves it out defaults to 0, and a
    section with two such variables is refused by the unique-id rule ("variables
    must have unique IDs"). Number them from 0 in the order they appear.
    """

    name: Optional[str] = None
    """
    The variable's name, and the key callers use for it in a send request's
    parameters object. Must start with a letter and hold only letters, digits and
    underscores.
    """

class UnionMember1(BaseModel):
    props: object

    type: Literal["link"]

    id: Optional[int] = None
    """
    The variable's index, and the number its {{index:variable}} placeholder refers
    to.

    Omitting it is only safe for a section holding a single variable. The field is a
    non-nullable int, so every variable that leaves it out defaults to 0, and a
    section with two such variables is refused by the unique-id rule ("variables
    must have unique IDs"). Number them from 0 in the order they appear.
    """

    name: Optional[str] = None
    """
    The variable's name, and the key callers use for it in a send request's
    parameters object. Must start with a letter and hold only letters, digits and
    underscores.
    """

class UnionMember2(BaseModel):
    props: object

    type: Literal["media"]

    id: Optional[int] = None
    """
    The variable's index, and the number its {{index:variable}} placeholder refers
    to.

    Omitting it is only safe for a section holding a single variable. The field is a
    non-nullable int, so every variable that leaves it out defaults to 0, and a
    section with two such variables is refused by the unique-id rule ("variables
    must have unique IDs"). Number them from 0 in the order they appear.
    """

    name: Optional[str] = None
    """
    The variable's name, and the key callers use for it in a send request's
    parameters object. Must start with a letter and hold only letters, digits and
    underscores.
    """

TemplateVariable: TypeAlias = Union[UnionMember0, UnionMember1, UnionMember2]