# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict, Required, Annotated

from .._utils import PropertyInfo

from .mutation_request_param import MutationRequestParam

__all__ = ["SenderProfileUpdateParams", "Body"]

class SenderProfileUpdateParams(TypedDict, total=False):
    body: Required[Body]
    """Changes a sender profile's own attributes.

    Only the profile's own attributes. Its identity, its markets and its compliance
    each get a sub-resource of their own; accepting them here as well would give
    every one of those fields two writers with different validation, and no way to
    say which won.

    Supply at least one change. Omitted fields keep their values. Only description
    can be cleared with null. Name, short_name and notifications must have a value
    when supplied.
    """

    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

class Body(MutationRequestParam, total=False):
    """
    Changes a sender profile's own attributes.

    Only the profile's own attributes. Its identity, its markets and its compliance each get a
    sub-resource of their own; accepting them here as well would give every one of those fields two writers
    with different validation, and no way to say which won.

    Supply at least one change. Omitted fields keep their values. Only description can be
    cleared with null. Name, short_name and notifications must have a value when supplied.
    """
    pass