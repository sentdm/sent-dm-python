# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional, List

from typing_extensions import TypeAliasType, TypeAlias

from .template_footer import TemplateFooter

from .template_header import TemplateHeader

from .._models import BaseModel

from .template_body import TemplateBody

from pydantic import Field as FieldInfo

from .template_button import TemplateButton

from . import authentication_config

__all__ = ["TemplateDefinition", "AuthenticationConfig", "Footer", "Header"]

AuthenticationConfig: TypeAlias = Union[authentication_config.AuthenticationConfig, Optional[object], None]

Footer: TypeAlias = Union[TemplateFooter, Optional[object], None]

Header: TypeAlias = Union[TemplateHeader, Optional[object], None]

class TemplateDefinition(BaseModel):
    """
    Complete definition of a message template including header, body, footer, and buttons
    """
    body: TemplateBody
    """Body section of a message template.

    A body picks one of two authoring strategies, and mixing them is refused
    (TemplateDefinitionValidator.HaveValidChannelConfiguration): a shared
    multiChannel body on its own, or an explicit sms + whatsapp pair, both present.

    multiChannel together with sms or whatsapp is rejected, and so is sms or
    whatsapp on its own — every template is expected to be deliverable on every
    channel. rcs is the one true override: it may accompany either strategy to vary
    the copy, but cannot stand alone.
    """

    authentication_config: Optional[AuthenticationConfig] = FieldInfo(alias = "authenticationConfig", default = None)
    """Configuration specific to AUTHENTICATION category templates (optional)"""

    buttons: Optional[List[TemplateButton]] = None
    """Optional list of interactive buttons (e.g., quick replies, URLs, phone numbers)"""

    definition_version: Optional[str] = FieldInfo(alias = "definitionVersion", default = None)
    """The version of the template definition format"""

    footer: Optional[Footer] = None
    """Optional template footer with optional variables"""

    header: Optional[Header] = None
    """Optional template header with optional variables"""