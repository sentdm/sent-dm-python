# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Required, Annotated, TypedDict

from .._utils import PropertyInfo
from .template_variable_param import TemplateVariableParam

__all__ = ["TemplateButtonPropsParam"]


class TemplateButtonPropsParam(TypedDict, total=False):
    """Except for OTP, include text.

    QUICK_REPLY needs quickReplyType, PHONE_NUMBER needs countryCode and phoneNumber, COPY_CODE needs offerCode, VOICE_CALL needs activeFor, and URL needs urlType and url. A dynamic URL needs one trailing variable.
    """

    active_for: Required[Annotated[int, PropertyInfo(alias="activeFor")]]

    country_code: Required[Annotated[str, PropertyInfo(alias="countryCode")]]

    offer_code: Required[Annotated[str, PropertyInfo(alias="offerCode")]]

    phone_number: Required[Annotated[str, PropertyInfo(alias="phoneNumber")]]

    quick_reply_type: Required[Annotated[str, PropertyInfo(alias="quickReplyType")]]
    """For QUICK_REPLY, use custom or pre-configured."""

    text: Required[str]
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

    url: Required[str]
    """An HTTP or HTTPS address.

    Static URLs have no variables. A dynamic URL ends in its single variable
    placeholder.
    """

    url_type: Required[Annotated[str, PropertyInfo(alias="urlType")]]
    """For URL, use static or dynamic."""

    variables: Required[Iterable[TemplateVariableParam]]
    """
    Variables embedded in a dynamic URL button (only when UrlType = dynamic). Count
    is capped by TemplateContentLimits.MaxUrlButtonVariables; the placeholder must
    appear at the end of Url (validated in TemplateDefinitionValidator).
    """

    autofill_text: Annotated[Optional[str], PropertyInfo(alias="autofillText")]

    otp_type: Annotated[Optional[str], PropertyInfo(alias="otpType")]

    package_name: Annotated[Optional[str], PropertyInfo(alias="packageName")]

    signature_hash: Annotated[Optional[str], PropertyInfo(alias="signatureHash")]
