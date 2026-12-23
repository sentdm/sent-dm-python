# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional

from .voice_callback_test_error_info import VoiceCallbackTestErrorInfo

from typing_extensions import TypeAliasType, TypeAlias

from .voice_callback_test_request_info import VoiceCallbackTestRequestInfo

from .voice_callback_test_response_info import VoiceCallbackTestResponseInfo

from ..._models import BaseModel

__all__ = ["VoiceCallbackTest", "Error", "Request", "Response"]

Error: TypeAlias = Union[VoiceCallbackTestErrorInfo, Optional[object], None]

Request: TypeAlias = Union[VoiceCallbackTestRequestInfo, Optional[object], None]

Response: TypeAlias = Union[VoiceCallbackTestResponseInfo, Optional[object], None]

class VoiceCallbackTest(BaseModel):
    """The verdict of a test question sent to your callback URL"""
    answer: Union[object, Optional[object], None] = None
    """
    Your answer as Sent read it, with numbers in E.164 and a missing caller id
    filled in. Set only when the outcome is ok.
    """

    call_id: Optional[str] = None
    """The call id the test question carried.

    It does not exist anywhere else and cannot be looked up.
    """

    error: Optional[Error] = None
    """What was wrong. Set only when the outcome is not ok."""

    outcome: Optional[str] = None
    """What happened: ok, timeout, connection_failed, http_error or invalid_answer"""

    request: Optional[Request] = None
    """Prepared request.

    Null if initial URL validation fails. A connection_failed result can include a
    request that never reached your endpoint.
    """

    response: Optional[Response] = None
    """What your endpoint answered. Null when no response arrived."""