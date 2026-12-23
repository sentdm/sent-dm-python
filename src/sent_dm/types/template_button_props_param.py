# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Annotated, TypedDict

from .._utils import PropertyInfo
from .template_variable_param import TemplateVariableParam

__all__ = ["TemplateButtonPropsParam"]


class TemplateButtonPropsParam(TypedDict, total=False):
    active_for: Annotated[int, PropertyInfo(alias="activeFor")]

    autofill_text: Annotated[Optional[str], PropertyInfo(alias="autofillText")]

    country_code: Annotated[str, PropertyInfo(alias="countryCode")]

    offer_code: Annotated[str, PropertyInfo(alias="offerCode")]

    otp_type: Annotated[Optional[str], PropertyInfo(alias="otpType")]

    package_name: Annotated[Optional[str], PropertyInfo(alias="packageName")]

    phone_number: Annotated[str, PropertyInfo(alias="phoneNumber")]

    quick_reply_type: Annotated[str, PropertyInfo(alias="quickReplyType")]

    signature_hash: Annotated[Optional[str], PropertyInfo(alias="signatureHash")]

    text: str
    """The button's label.

    Required for every button type, and capped at
    TemplateContentLimits.MaxButtonTextLength (25) characters.

    Meta accepts only static text here, so a label is refused when it contains a
    {{...}} variable placeholder, a newline, an emoji, or WhatsApp formatting markup
    (\\**, \\__, ~) — enforced by ApplyButtonLabelContentRules in
    TemplateButtonValidator. Meta reports all four as one error: "Buttons can't have
    any variables, newlines, emojis, or formatting characters."

    AUTHENTICATION OTP buttons are the exception: Meta auto-localizes their label
    from the template language, and the converter drops whatever text was sent.
    """

    url: str
    """Static URLs have no variables.

    A dynamic URL ends in its single variable placeholder.
    """

    url_type: Annotated[str, PropertyInfo(alias="urlType")]

    variables: Iterable[TemplateVariableParam]
    """
    Variables embedded in a dynamic URL button (only when UrlType = dynamic). Count
    is capped by TemplateContentLimits.MaxUrlButtonVariables; the placeholder must
    appear at the end of Url (validated in TemplateDefinitionValidator).
    """
