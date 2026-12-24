# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Optional
from typing_extensions import Required, TypeAlias, TypedDict

__all__ = ["TemplateRefParam", "UnionMember0", "UnionMember1", "UnionMember2"]


class UnionMember0(TypedDict, total=False):
    id: Required[str]

    name: Optional[str]
    """Template name (mutually exclusive with id and slug)"""

    parameters: Optional[Dict[str, str]]
    """Template variable parameters for personalization, keyed by variable name.

    Every variable the template declares is required; GET /v3/templates/{id} lists
    them. Supplying a key the template does not declare is ignored.

    Media headers. A template whose header is an image (designed in WhatsApp Manager
    and imported into Sent) declares a reserved header_image key. Its value is a
    publicly reachable https URL that Meta fetches at send time — Sent does not host
    the asset, and the sample approved with the template is not reused. The key is
    derived from the header's media type, so header_video and header_document follow
    the same shape when those formats ship.

    "parameters": { "header_image": "https://cdn.example.com/banner.jpg", "name":
    "John Doe" }
    """

    slug: Optional[str]
    """
    Template slug (mutually exclusive with id and name): the stable name every
    template on this account carries (GET /v3/templates lists them). Compared
    case-insensitively.
    """


class UnionMember1(TypedDict, total=False):
    slug: Required[str]

    id: Optional[str]
    """Template ID (mutually exclusive with slug and name)"""

    name: Optional[str]
    """Template name (mutually exclusive with id and slug)"""

    parameters: Optional[Dict[str, str]]
    """Template variable parameters for personalization, keyed by variable name.

    Every variable the template declares is required; GET /v3/templates/{id} lists
    them. Supplying a key the template does not declare is ignored.

    Media headers. A template whose header is an image (designed in WhatsApp Manager
    and imported into Sent) declares a reserved header_image key. Its value is a
    publicly reachable https URL that Meta fetches at send time — Sent does not host
    the asset, and the sample approved with the template is not reused. The key is
    derived from the header's media type, so header_video and header_document follow
    the same shape when those formats ship.

    "parameters": { "header_image": "https://cdn.example.com/banner.jpg", "name":
    "John Doe" }
    """


class UnionMember2(TypedDict, total=False):
    name: Required[str]

    id: Optional[str]
    """Template ID (mutually exclusive with slug and name)"""

    parameters: Optional[Dict[str, str]]
    """Template variable parameters for personalization, keyed by variable name.

    Every variable the template declares is required; GET /v3/templates/{id} lists
    them. Supplying a key the template does not declare is ignored.

    Media headers. A template whose header is an image (designed in WhatsApp Manager
    and imported into Sent) declares a reserved header_image key. Its value is a
    publicly reachable https URL that Meta fetches at send time — Sent does not host
    the asset, and the sample approved with the template is not reused. The key is
    derived from the header's media type, so header_video and header_document follow
    the same shape when those formats ship.

    "parameters": { "header_image": "https://cdn.example.com/banner.jpg", "name":
    "John Doe" }
    """

    slug: Optional[str]
    """
    Template slug (mutually exclusive with id and name): the stable name every
    template on this account carries (GET /v3/templates lists them). Compared
    case-insensitively.
    """


TemplateRefParam: TypeAlias = Union[UnionMember0, UnionMember1, UnionMember2]
