# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional

from .profile_completion_result import ProfileCompletionResult

from typing_extensions import TypeAliasType, TypeAlias

from .error_detail import ErrorDetail

from .._models import BaseModel

from .api_meta import APIMeta

__all__ = ["APIResponseOfProfileCompletionResult", "Data", "Error"]

Data: TypeAlias = Union[ProfileCompletionResult, Optional[object], None]

Error: TypeAlias = Union[ErrorDetail, Optional[object], None]

class APIResponseOfProfileCompletionResult(BaseModel):
    """Standard API response envelope for all v3 endpoints"""
    data: Optional[Data] = None
    """The response data (null if error)"""

    error: Optional[Error] = None
    """Error details. Omitted on success."""

    meta: Optional[APIMeta] = None
    """Request and response metadata"""

    success: Optional[bool] = None
    """Indicates whether the request was successful"""