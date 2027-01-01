# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from datetime import datetime

from .._models import BaseModel
from .webhook_sender_profile import WebhookSenderProfile

__all__ = ["WebhookResponse"]


class WebhookResponse(BaseModel):
    id: Optional[str] = None

    agent_id: Optional[str] = None
    """
    The Sent agent whose events alone this webhook receives; absent on a webhook of
    the whole account.
    """

    consecutive_failures: Optional[int] = None
    """
    Always 0: a webhook's deliveries are in its events (GET
    /v3/webhooks/{id}/events).
    """

    created_at: Optional[datetime] = None

    created_by_agent_id: Optional[str] = None
    """
    The agent that created this webhook, or null when no agent did, which includes
    every webhook from before this was recorded. Read-only, and only a label: it
    does not limit the events the webhook receives.
    """

    customer_id: Optional[str] = None
    """Customer that owns the webhook.

    An inherited webhook belongs to the organization, even when a sender profile
    reads it.
    """

    display_name: Optional[str] = None

    endpoint_url: Optional[str] = None

    event_filters: Optional[Dict[str, List[str]]] = None

    event_types: Optional[List[str]] = None

    is_active: Optional[bool] = None

    is_inheritable: Optional[bool] = None
    """
    Whether the webhook also receives its organization's sender profiles' events,
    and each profile sees it and reads the events about itself.
    """

    last_delivery_attempt_at: Optional[datetime] = None
    """
    Always null: a webhook's deliveries are in its events (GET
    /v3/webhooks/{id}/events).
    """

    last_successful_delivery_at: Optional[datetime] = None
    """
    Always null: a webhook's deliveries are in its events (GET
    /v3/webhooks/{id}/events).
    """

    retry_count: Optional[int] = None

    sender_profile: Optional[WebhookSenderProfile] = None
    """Deprecated: no longer returned.

    The events a version 1 webhook's sender profile copies received.
    """

    signing_secret: Optional[str] = None

    timeout_seconds: Optional[int] = None

    updated_at: Optional[datetime] = None

    webhook_version: Optional[int] = None
    """Always 2."""
