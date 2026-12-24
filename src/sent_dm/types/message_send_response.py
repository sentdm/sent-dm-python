# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from .._models import BaseModel
from .api_meta import APIMeta
from .error_detail import ErrorDetail
from .message_send_result import MessageSendResult

__all__ = ["MessageSendResponse"]


class MessageSendResponse(BaseModel):
    """Standard API response envelope for all v3 endpoints"""

    data: MessageSendResult
    """The result of a multi-recipient send.

    Declared here rather than in the service layer. POST /v3/messages used to
    publish MessageSendResult — a type in Common.Services.Messaging.Contracts — so
    the public contract was whatever the send service happened to return, and
    changing that service for an internal reason changed the API. The service keeps
    its result; this is what a caller sees, and the mapping between them is a
    decision the endpoint makes.

    The shape of an immediate send: it never has a scheduled_at key. A send that
    carried scheduled_at is a ScheduledSendMessageResponse, and the endpoint decides
    which of the two to answer with. From always returns this type.
    """

    meta: APIMeta
    """Request and response metadata"""

    success: Literal[True]
    """Indicates whether the request was successful"""

    error: Optional[ErrorDetail] = None
    """Error information"""
