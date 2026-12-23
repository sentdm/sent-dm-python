# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional, List

from .._models import BaseModel

from typing_extensions import Literal, TypeAliasType, TypeAlias

from pydantic import Field as FieldInfo

__all__ = ["TemplateButton", "UnionMember0", "UnionMember1", "UnionMember2", "UnionMember3", "UnionMember4", "UnionMember5", "UnionMember5Props", "UnionMember5PropsURLType", "UnionMember5PropsUnionMember1"]

class UnionMember0(BaseModel):
    props: object

    type: Literal["QUICK_REPLY"]

    id: Optional[int] = None
    """The button's identifier (1-based index), unique within the template.

    Omitting it is only safe for a template holding a single button. The field is a
    non-nullable int, so every button that leaves it out defaults to 0, and two such
    buttons are refused by the unique-id rule ("Button IDs must be unique"). Number
    them from 1 in the order they should appear — order matters on RCS, where only
    the first four buttons render.
    """

class UnionMember1(BaseModel):
    props: object

    type: Literal["PHONE_NUMBER"]

    id: Optional[int] = None
    """The button's identifier (1-based index), unique within the template.

    Omitting it is only safe for a template holding a single button. The field is a
    non-nullable int, so every button that leaves it out defaults to 0, and two such
    buttons are refused by the unique-id rule ("Button IDs must be unique"). Number
    them from 1 in the order they should appear — order matters on RCS, where only
    the first four buttons render.
    """

class UnionMember2(BaseModel):
    props: object

    type: Literal["COPY_CODE"]

    id: Optional[int] = None
    """The button's identifier (1-based index), unique within the template.

    Omitting it is only safe for a template holding a single button. The field is a
    non-nullable int, so every button that leaves it out defaults to 0, and two such
    buttons are refused by the unique-id rule ("Button IDs must be unique"). Number
    them from 1 in the order they should appear — order matters on RCS, where only
    the first four buttons render.
    """

class UnionMember3(BaseModel):
    props: object

    type: Literal["VOICE_CALL"]

    id: Optional[int] = None
    """The button's identifier (1-based index), unique within the template.

    Omitting it is only safe for a template holding a single button. The field is a
    non-nullable int, so every button that leaves it out defaults to 0, and two such
    buttons are refused by the unique-id rule ("Button IDs must be unique"). Number
    them from 1 in the order they should appear — order matters on RCS, where only
    the first four buttons render.
    """

class UnionMember4(BaseModel):
    props: object

    type: Literal["OTP"]

    id: Optional[int] = None
    """The button's identifier (1-based index), unique within the template.

    Omitting it is only safe for a template holding a single button. The field is a
    non-nullable int, so every button that leaves it out defaults to 0, and two such
    buttons are refused by the unique-id rule ("Button IDs must be unique"). Number
    them from 1 in the order they should appear — order matters on RCS, where only
    the first four buttons render.
    """

class UnionMember5PropsURLType(BaseModel):
    url_type: Literal["static"] = FieldInfo(alias = "urlType")

class UnionMember5PropsUnionMember1(BaseModel):
    variables: List[object]

    url: Optional[str] = None

    url_type: Optional[Literal["dynamic"]] = FieldInfo(alias = "urlType", default = None)

UnionMember5Props: TypeAlias = Union[UnionMember5PropsURLType, UnionMember5PropsUnionMember1]

class UnionMember5(BaseModel):
    props: UnionMember5Props

    type: Literal["URL"]

    id: Optional[int] = None
    """The button's identifier (1-based index), unique within the template.

    Omitting it is only safe for a template holding a single button. The field is a
    non-nullable int, so every button that leaves it out defaults to 0, and two such
    buttons are refused by the unique-id rule ("Button IDs must be unique"). Number
    them from 1 in the order they should appear — order matters on RCS, where only
    the first four buttons render.
    """

TemplateButton: TypeAlias = Union[UnionMember0, UnionMember1, UnionMember2, UnionMember3, UnionMember4, UnionMember5]