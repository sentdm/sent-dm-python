# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["StlTemplate", "Variables"]


class Variables(BaseModel):
    example: str
    """Aliases: Sample value.

    Group: Approved templates and free-form messages. Usage: Send it as the
    variable's sample for template review, and show it in previews. Not needed on
    free-form channels.
    """

    default: Optional[str] = None
    """Aliases: Fallback value, Saved value.

    Group: Approved templates and free-form messages. Usage: Fill the variable with
    it when a send gives no value, so the variable is optional; a send that gives
    one overrides it. Leave it out to make every send give a value.
    """

    pattern: Optional[str] = None
    """Aliases: Format, Validation, Regex.

    Group: Approved templates and free-form messages. Usage: Refuse a send whose
    value for the variable does not match this regular expression, which is not
    anchored: write ^ and $ to match the whole value. The example and the default
    must match it. Only for a variable standing for text; a file's address, a
    coordinate or a date-time has its own format.
    """


class StlTemplate(BaseModel):
    """Aliases: Message template, Templates.

    Group: Approved templates and free-form messages. Usage: Map it to the channel's template object where one exists (WhatsApp; Viber in Russia, Ukraine and Belarus) to submit for approval; free-form channels read only its variables. Leave it out for a free-form message.
    """

    category: Optional[Literal["marketing", "utility", "authentication"]] = None
    """Aliases: Template category.

    Group: Approved templates and free-form messages. Usage: Map it to the template
    category for review, and check category-only features against it (a carousel is
    marketing only; a location header is utility and marketing only). Drop it on
    free-form channels.
    """

    name: Optional[str] = None
    """Aliases: Template name.

    Group: Approved templates and free-form messages. Usage: Map it to the template
    name when submitting for approval. Not used on free-form channels; drop it
    there.
    """

    variables: Optional[Dict[str, Variables]] = None
    """Aliases: Variables.

    Group: Approved templates and free-form messages. Usage: Read it to find each
    {{name}} in the text and its example value; send the examples for template
    review and fill the real values at send time. Keep it on every channel that
    sends personalized text.
    """
