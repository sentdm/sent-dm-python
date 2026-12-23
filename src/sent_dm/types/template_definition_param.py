# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from .template_body_param import TemplateBodyParam

from typing import Optional, Iterable, Union

from .template_button_param import TemplateButtonParam

from .authentication_config_param import AuthenticationConfigParam

from typing_extensions import TypeAliasType, TypeAlias, TypedDict, Required, Annotated

from .template_footer_param import TemplateFooterParam

from .template_header_param import TemplateHeaderParam

from .._utils import PropertyInfo

__all__ = ["TemplateDefinitionParam", "AuthenticationConfig", "Footer", "Header"]

AuthenticationConfig: TypeAlias = Union[AuthenticationConfigParam, Optional[object]]

Footer: TypeAlias = Union[TemplateFooterParam, Optional[object]]

Header: TypeAlias = Union[TemplateHeaderParam, Optional[object]]

class TemplateDefinitionParam(TypedDict, total=False):
    """
    Complete definition of a message template including header, body, footer, and buttons
    """
    body: Required[TemplateBodyParam]
    """Body section of a message template.

    A body picks one of two authoring strategies, and mixing them is refused
    (TemplateDefinitionValidator.HaveValidChannelConfiguration): a shared
    multiChannel body on its own, or an explicit sms + whatsapp pair, both present.

    multiChannel together with sms or whatsapp is rejected, and so is sms or
    whatsapp on its own — every template is expected to be deliverable on every
    channel. rcs is the one true override: it may accompany either strategy to vary
    the copy, but cannot stand alone.
    """

    authentication_config: Annotated[Optional[AuthenticationConfig], PropertyInfo(alias="authenticationConfig")]
    """Configuration specific to AUTHENTICATION category templates (optional)"""

    buttons: Optional[Iterable[TemplateButtonParam]]
    """Optional list of interactive buttons (e.g., quick replies, URLs, phone numbers)"""

    definition_version: Annotated[Optional[str], PropertyInfo(alias="definitionVersion")]
    """The version of the template definition format"""

    footer: Optional[Footer]
    """Optional template footer with optional variables"""

    header: Optional[Header]
    """Optional template header with optional variables"""