# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["MarketUpdateParams", "Body"]


class MarketUpdateParams(TypedDict, total=False):
    channel: Required[str]

    country: Required[str]

    body: Required[Body]
    """Base for v3 request DTOs.

    The API key is not bound here: CustomerV3AuthenticationHandler reads it from the
    headers and endpoints read the customer from the CustomerId claim. An endpoint
    that takes no input uses FastEndpoints' EmptyRequest, because a request DTO with
    nothing to bind fails on its first request.
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    x_profile_id: Annotated[str, PropertyInfo(alias="x-profile-id")]


class Body(total=False):
    """Base for v3 request DTOs.

    The API key is not bound here: CustomerV3AuthenticationHandler reads it from
    the headers and endpoints read the customer from the CustomerId claim. An endpoint that takes no input
    uses FastEndpoints' EmptyRequest, because a request DTO with nothing to bind fails on its first request.
    """

    pass
