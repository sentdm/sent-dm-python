# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict, Required, Annotated, TypeAliasType, TypeAlias

from .._utils import PropertyInfo

from typing import Iterable, Union

__all__ = ["TemplateButtonParam", "UnionMember0", "UnionMember1", "UnionMember2", "UnionMember3", "UnionMember4", "UnionMember5", "UnionMember5Props", "UnionMember5PropsURLType", "UnionMember5PropsUnionMember1"]

class UnionMember0(TypedDict, total=False):
    props: Required[object]

    type: Required[Literal["QUICK_REPLY"]]

    id: int
    """The button's identifier (1-based index), unique within the template.

    Omitting it is only safe for a template holding a single button. The field is a
    non-nullable int, so every button that leaves it out defaults to 0, and two such
    buttons are refused by the unique-id rule ("Button IDs must be unique"). Number
    them from 1 in the order they should appear — order matters on RCS, where only
    the first four buttons render.
    """

class UnionMember1(TypedDict, total=False):
    props: Required[object]

    type: Required[Literal["PHONE_NUMBER"]]

    id: int
    """The button's identifier (1-based index), unique within the template.

    Omitting it is only safe for a template holding a single button. The field is a
    non-nullable int, so every button that leaves it out defaults to 0, and two such
    buttons are refused by the unique-id rule ("Button IDs must be unique"). Number
    them from 1 in the order they should appear — order matters on RCS, where only
    the first four buttons render.
    """

class UnionMember2(TypedDict, total=False):
    props: Required[object]

    type: Required[Literal["COPY_CODE"]]

    id: int
    """The button's identifier (1-based index), unique within the template.

    Omitting it is only safe for a template holding a single button. The field is a
    non-nullable int, so every button that leaves it out defaults to 0, and two such
    buttons are refused by the unique-id rule ("Button IDs must be unique"). Number
    them from 1 in the order they should appear — order matters on RCS, where only
    the first four buttons render.
    """

class UnionMember3(TypedDict, total=False):
    props: Required[object]

    type: Required[Literal["VOICE_CALL"]]

    id: int
    """The button's identifier (1-based index), unique within the template.

    Omitting it is only safe for a template holding a single button. The field is a
    non-nullable int, so every button that leaves it out defaults to 0, and two such
    buttons are refused by the unique-id rule ("Button IDs must be unique"). Number
    them from 1 in the order they should appear — order matters on RCS, where only
    the first four buttons render.
    """

class UnionMember4(TypedDict, total=False):
    props: Required[object]

    type: Required[Literal["OTP"]]

    id: int
    """The button's identifier (1-based index), unique within the template.

    Omitting it is only safe for a template holding a single button. The field is a
    non-nullable int, so every button that leaves it out defaults to 0, and two such
    buttons are refused by the unique-id rule ("Button IDs must be unique"). Number
    them from 1 in the order they should appear — order matters on RCS, where only
    the first four buttons render.
    """

class UnionMember5PropsURLType(TypedDict, total=False):
    url_type: Required[Annotated[Literal["static"], PropertyInfo(alias="urlType")]]

class UnionMember5PropsUnionMember1(TypedDict, total=False):
    variables: Required[Iterable[object]]

    url: str

    url_type: Annotated[Literal["dynamic"], PropertyInfo(alias="urlType")]

UnionMember5Props: TypeAlias = Union[UnionMember5PropsURLType, UnionMember5PropsUnionMember1]

class UnionMember5(TypedDict, total=False):
    props: Required[UnionMember5Props]

    type: Required[Literal["URL"]]

    id: int
    """The button's identifier (1-based index), unique within the template.

    Omitting it is only safe for a template holding a single button. The field is a
    non-nullable int, so every button that leaves it out defaults to 0, and two such
    buttons are refused by the unique-id rule ("Button IDs must be unique"). Number
    them from 1 in the order they should appear — order matters on RCS, where only
    the first four buttons render.
    """

TemplateButtonParam: TypeAlias = Union[UnionMember0, UnionMember1, UnionMember2, UnionMember3, UnionMember4, UnionMember5]