# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional, List

from ...error_detail import ErrorDetail

from typing_extensions import TypeAliasType, TypeAlias

from ...._models import BaseModel

from .call_participant import CallParticipant

from ...api_meta import APIMeta

__all__ = ["APIResponseOfListOfCallParticipant", "Error"]

Error: TypeAlias = Union[ErrorDetail, Optional[object], None]

class APIResponseOfListOfCallParticipant(BaseModel):
    """Standard API response envelope for all v3 endpoints"""
    data: Optional[List[CallParticipant]] = None
    """The response data (null if error)"""

    error: Optional[Error] = None
    """Error details. Omitted on success."""

    meta: Optional[APIMeta] = None
    """Request and response metadata"""

    success: Optional[bool] = None
    """Indicates whether the request was successful"""