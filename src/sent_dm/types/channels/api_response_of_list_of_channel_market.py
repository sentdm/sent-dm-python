# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional, List

from ..error_detail import ErrorDetail

from typing_extensions import TypeAliasType, TypeAlias

from ..._models import BaseModel

from .channel_market import ChannelMarket

from ..api_meta import APIMeta

__all__ = ["APIResponseOfListOfChannelMarket", "Error"]

Error: TypeAlias = Union[ErrorDetail, Optional[object], None]

class APIResponseOfListOfChannelMarket(BaseModel):
    """Standard API response envelope for all v3 endpoints"""
    data: Optional[List[ChannelMarket]] = None
    """The response data (null if error)"""

    error: Optional[Error] = None
    """Error details. Omitted on success."""

    meta: Optional[APIMeta] = None
    """Request and response metadata"""

    success: Optional[bool] = None
    """Indicates whether the request was successful"""