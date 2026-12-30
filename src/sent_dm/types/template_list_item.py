# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from .._models import BaseModel
from .any_template_definition import AnyTemplateDefinition
from .template_channel_status import TemplateChannelStatus

__all__ = ["TemplateListItem"]


class TemplateListItem(BaseModel):
    """
    A template as GET /v3/templates lists it: where it stands on each channel, without its versions.
    """

    customer_id: str
    """Which customer owns this — the key's own, or the profile named in x-profile-id.

    Says whose resource this is, which the resource's own id does not.
    """

    id: Optional[str] = None
    """Unique template identifier"""

    auto_reply_action: Optional[str] = None
    """
    Which consent keyword this template answers, when it is one of Sent's
    auto-replies: OPT_IN, OPT_OUT, HELP, or OTHER for a customer-defined keyword.
    Null for an ordinary template, and omitted from the response, so its presence is
    the answer to "is this an auto-reply".

    Deliberately not required, unlike CustomerId, even though the same "no single
    mapper" argument applies: NJsonSchema publishes a C# required member in the
    schema's required array, so the contract would have advertised a field this
    response omits for every ordinary template, and a generated client could refuse
    the common case. A compile-time guard is not worth a wrong published contract.
    Every mapping site sets it explicitly, and TemplateResponseSchemaTests pins the
    field as optional so it cannot be reintroduced.
    """

    auto_reply_channel: Optional[str] = None
    """
    Where the auto-reply applies, with auto_reply_number_type and auto_reply_sender:
    the channel (sms, whatsapp, rcs), on sms narrowed to one number type or one of
    the account's own numbers. All absent: the whole account. Set when the
    auto-reply is created, and fixed after.
    """

    auto_reply_keywords: Optional[List[str]] = None
    """The words that trigger the auto-reply, in upper case.

    Omitted for an ordinary template, like auto_reply_action.
    """

    auto_reply_number_type: Optional[str] = None

    auto_reply_sender: Optional[str] = None

    category: Optional[str] = None
    """Template category: MARKETING, UTILITY, AUTHENTICATION"""

    channel_statuses: Optional[List[TemplateChannelStatus]] = None
    """
    Where the template stands on each channel it was submitted for, in canonical
    order (sms, whatsapp, rcs, mms). A channel sends the template only while its
    entry is APPROVED, whatever status says of the template as a whole. Empty for a
    template that was never submitted. GET /v3/templates/{id} has it per version, in
    versions.
    """

    channels: Optional[List[str]] = None
    """
    The channels this template's definition can render on, in canonical order: sms,
    whatsapp, rcs, mms.

    Derived from the definition's body, mirroring each channel's send-time fallback
    chain, so a channel is listed only when a real body would be produced for it:
    SMS reads sms ?? multiChannel, WhatsApp reads whatsapp ?? multiChannel, and RCS
    and MMS read rcs ?? multiChannel ?? sms and mms ?? multiChannel ?? sms. A
    multiChannel body therefore reports all four, and the extra SMS fallback is why
    an sms/whatsapp pair reports RCS and MMS too.

    This says what the content can render on, not what may be sent: sending also
    needs the template approved for that channel, and MMS needs an attachment, from
    media_urls or the template's mms body.
    """

    content_format: Optional[str] = None
    """
    legacy for a template with a definition, or content for one written as content
    (STL)
    """

    created_at: Optional[datetime] = None
    """When the template was created"""

    created_by_agent_id: Optional[str] = None
    """
    The agent that created this template, or null when every agent of the account
    can use it. Read-only: set by Sent when a deployed agent, or the Composer for
    the agent it builds, creates the template, and never changed afterwards.
    """

    definition: Optional[AnyTemplateDefinition] = None
    """
    What a template sends: a legacy definition, or an STL document (an object with
    `stlVersion`).
    """

    is_published: Optional[bool] = None
    """Whether the template is published and active"""

    language: Optional[str] = None
    """Template language code (e.g., en_US)"""

    name: Optional[str] = None
    """Template display name"""

    slug: Optional[str] = None
    """
    The template's slug: a stable, URL-safe name a send can use in place of the id
    (template.slug on POST /v3/messages). Given at creation from the name and never
    changed.
    """

    status: Optional[str] = None
    """Template status: DRAFT, PENDING, APPROVED, REJECTED, PAUSED, DISABLED or
    REVOKED.

    A template created with submit_for_review: false starts as DRAFT and stays there
    until it is submitted.

    Describes what the template sends, as do channels and variables: while an edit
    of an approved template is in review, or after it was rejected, the template
    stays APPROVED and keeps sending its approved content, and GET
    /v3/templates/{id} lists the edit in versions.
    """

    updated_at: Optional[datetime] = None
    """When the template was last updated"""

    variables: Optional[List[str]] = None
    """Template variables for personalization"""
