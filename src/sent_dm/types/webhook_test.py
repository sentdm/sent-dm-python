# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from .._models import BaseModel

from typing import Optional

__all__ = ["WebhookTest"]

class WebhookTest(BaseModel):
    message: Optional[str] = None

    success: Optional[bool] = None