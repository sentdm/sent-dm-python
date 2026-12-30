# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Optional

import httpx

from ..types import (
    template_list_params,
    template_create_params,
    template_delete_params,
    template_update_params,
    template_retrieve_params,
)
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, SequenceNotStr, omit, not_given
from .._utils import path_template, maybe_transform, strip_not_given, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..pagination import SyncTemplatesPage, AsyncTemplatesPage
from .._base_client import AsyncPaginator, make_request_options
from ..types.template_list_item import TemplateListItem
from ..types.api_response_template import APIResponseTemplate
from ..types.any_template_definition_param import AnyTemplateDefinitionParam

__all__ = ["TemplatesResource", "AsyncTemplatesResource"]


class TemplatesResource(SyncAPIResource):
    """Reusable message bodies with named variables.

    A template is substituted at send time from the values you pass, so the copy lives here rather than in your application. WhatsApp templates additionally need Meta's approval before they can be sent, and a template's channel status reports where that stands — an approved SMS template and an unapproved WhatsApp one are the same template in two states.
    """

    @cached_property
    def with_raw_response(self) -> TemplatesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sentdm/sent-dm-python#accessing-raw-response-data-eg-headers
        """
        return TemplatesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> TemplatesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sentdm/sent-dm-python#with_streaming_response
        """
        return TemplatesResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        auto_create_for_sp: bool | Omit = omit,
        auto_reply_action: Optional[str] | Omit = omit,
        auto_reply_channel: Optional[str] | Omit = omit,
        auto_reply_keywords: Optional[SequenceNotStr[str]] | Omit = omit,
        auto_reply_number_type: Optional[str] | Omit = omit,
        auto_reply_sender: Optional[str] | Omit = omit,
        category: Optional[str] | Omit = omit,
        channel_definitions: Optional[Dict[str, Optional[object]]] | Omit = omit,
        creation_source: Optional[str] | Omit = omit,
        definition: AnyTemplateDefinitionParam | Omit = omit,
        language: Optional[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        sandbox: bool | Omit = omit,
        submit_for_review: bool | Omit = omit,
        idempotency_key: str | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseTemplate:
        """Creates a new message template with header, body, footer, and buttons.

        The
        template can be submitted for review immediately or saved as draft for later
        submission. `name` is optional: when omitted or blank, a name is generated from
        the template's content. It can be changed afterwards with
        `PUT /v3/templates/{id}`. `definition` is either a legacy definition or an STL
        document (an object with `stlVersion`, see stl.schema.json). An STL template
        left without `name` or `language` (or with `language` set to `AUTO`) gets them
        from its text, and one left without `category` gets one too; its optional
        `channel_definitions` gives channels STL documents of their own (for example
        `sms`), and `submit_for_review` submits it. It answers `content_format: content`
        with the STL under `pending` until a version is approved. An STL template's
        `language` can be changed with `PUT /v3/templates/{id}`; WhatsApp takes it with
        the next version submitted. An STL document that is not valid answers 400
        VALIDATION_001 with `details` keyed by the path inside it (for example
        `definition.buttons.0.url`, or `channel_definitions.sms.body` for a channel's
        own). `created_by_agent_id` in the answer is read-only and not a request field:
        Sent sets it to the deployed agent whose conversation creates the template (or
        to the agent the Composer is building), and to null for anyone else. It is a
        label, not a limit: every agent of the account can see and use every template.

        To create an auto-reply, the fixed answer to a keyword a contact sends, set
        `auto_reply_action` and give `auto_reply_keywords`. A template created without
        `auto_reply_action` is an ordinary one: it never answers a keyword, whatever its
        name or text says, and cannot be turned into an auto-reply afterwards. An
        auto-reply takes a legacy `definition` only (for example
        `{"body": {"multiChannel": {"type": "text", "template": "We are open 9 to 5."}}}`),
        its text cannot use variables, and it is reviewed by Sent on every channel once
        submitted and answers only when approved. Left without `name` it is called
        `Auto-Reply (ACTION)`, for example `Auto-Reply (HELP)`, and left without
        `category` it is `UTILITY`. The advice below to write templates as STL is not
        for auto-replies yet.

        Legacy definitions are deprecated and stop being accepted on 1 March 2027; write
        templates as STL (an object with `stlVersion`). A request whose `definition` is
        a legacy one is answered with the headers `Deprecation: true` and
        `Link: <https://sent.dm/stl/1.0/stl.schema.json>; rel="successor-version"`.

        Args:
          auto_create_for_sp: Create this template automatically on every sender profile of the organization,
              now and in future (default: false). Accepted only from an organization that has
              been enabled for it, and only at creation — it cannot be changed afterwards.

          auto_reply_action: Makes this template an auto-reply: the category of keyword it answers. `OPT_OUT`
              (STOP), `OPT_IN` (START), `HELP`, or `OTHER` for keywords of your own. Leave it
              out for an ordinary template, which never answers a keyword. Set at creation
              only. An auto-reply is written as a legacy `definition`, not an STL document,
              and its text cannot use variables: a keyword supplies no values.

          auto_reply_channel: Where the auto-reply applies: `sms`, `whatsapp` or `rcs`. Left out, it answers
              on the whole account. Set at creation only. Only with `auto_reply_action`.

          auto_reply_keywords: The words that trigger the auto-reply (for example `["HOURS", "OPEN"]`), matched
              on the whole message in any case. Required unless `auto_reply_channel` is given
              with `OPT_OUT`, `OPT_IN` or `HELP`, which then default to their standard words.
              On the whole account those standard words belong to Sent's default replies,
              which are added first when the account has none yet: edit the default with
              `PUT /v3/templates/{id}` to change what it says, or give words of your own here.
              Letters, digits, spaces, hyphens and underscores, up to 50 characters each and
              500 together. Only with `auto_reply_action`.

          auto_reply_number_type: Narrows an `sms` auto-reply to one type of number: `SHORT_CODE`,
              `SHORT_CODE_SHARED`, `TOLL_FREE`, `TEN_DLC`, `LOCAL`, `NATIONAL` or `MOBILE`.
              Only with `auto_reply_channel` `sms`.

          auto_reply_sender: Narrows an `sms` auto-reply to one number or short code the account holds (for
              example `+15550100200`). Only with `auto_reply_channel` `sms`.

          category: Template category: MARKETING, UTILITY, AUTHENTICATION (optional, auto-detected
              if not provided; an auto-reply is UTILITY) When nonblank, use MARKETING, UTILITY
              or AUTHENTICATION.

          channel_definitions: STL documents of channels that send content of their own instead of definition,
              by channel name (for example sms). Only with an STL definition; a null value
              gives that channel nothing of its own.

          creation_source: Reserved after trimming, ignoring case: from-org-template,
              from-inherited-template, from-agent and from-mcp.

          definition: What a template sends: a legacy definition, or an STL document (an object with
              `stlVersion`).

          language: Template language code (e.g., en_US) (optional, auto-detected if not provided)

          name: Template display name (optional). When omitted or blank, a name is generated
              from the template's content, and an auto-reply is called `Auto-Reply (ACTION)`,
              for example `Auto-Reply (HELP)`. It can be changed afterwards with PUT
              /v3/templates/{id}. Up to 255 characters after trimming.

          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          submit_for_review: Whether to submit the template for review after creation (default: false)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {
            **strip_not_given(
                {
                    "Idempotency-Key": idempotency_key,
                    "x-profile-id": x_profile_id,
                }
            ),
            **(extra_headers or {}),
        }
        return self._post(
            "/v3/templates",
            body=maybe_transform(
                {
                    "auto_create_for_sp": auto_create_for_sp,
                    "auto_reply_action": auto_reply_action,
                    "auto_reply_channel": auto_reply_channel,
                    "auto_reply_keywords": auto_reply_keywords,
                    "auto_reply_number_type": auto_reply_number_type,
                    "auto_reply_sender": auto_reply_sender,
                    "category": category,
                    "channel_definitions": channel_definitions,
                    "creation_source": creation_source,
                    "definition": definition,
                    "language": language,
                    "name": name,
                    "sandbox": sandbox,
                    "submit_for_review": submit_for_review,
                },
                template_create_params.TemplateCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseTemplate,
        )

    def retrieve(
        self,
        id: str,
        *,
        version: Optional[int] | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseTemplate:
        """Retrieves a specific template by its ID.

        `status` and `definition` describe what
        the template sends now; for a template written as content (STL,
        `content_format: content`), `definition` is the STL document, null until a
        version is approved. `versions` lists the latest version and each older one a
        channel still needs, newest first, with its content and its review on each
        channel: `live` says which version a channel sends, and `reviewer` who a channel
        in review is waiting on (`meta` or `sent`). An edit not submitted yet is listed
        as `DRAFT`. The `version` query parameter returns that version alone in
        `versions` (404 when the template has no such version, 400 for a number below
        1). A legacy template keeps no earlier versions and lists the current one as
        version 1. Example:
        `"definition": { "stlVersion": "1.0", "body": "Your order shipped" }`.

        Args:
          version: The one version to return in versions, a number from 1. Without it, the latest
              version and each older one a channel still needs. A legacy template has version
              1 only.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {**strip_not_given({"x-profile-id": x_profile_id}), **(extra_headers or {})}
        return self._get(
            path_template("/v3/templates/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"version": version}, template_retrieve_params.TemplateRetrieveParams),
            ),
            cast_to=APIResponseTemplate,
        )

    def update(
        self,
        id: str,
        *,
        category: Optional[str] | Omit = omit,
        channel_definitions: Optional[Dict[str, Optional[object]]] | Omit = omit,
        definition: Optional[AnyTemplateDefinitionParam] | Omit = omit,
        language: Optional[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        sandbox: bool | Omit = omit,
        submit_for_review: bool | Omit = omit,
        idempotency_key: str | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseTemplate:
        """
        Updates an existing template's name, category, language, definition, or submits
        it for review. `created_by_agent_id` is read-only: no update changes it. While a
        legacy template is in review (status PENDING, or any channel awaiting a verdict)
        its definition, category and language are frozen and a resubmission is refused —
        those requests answer 409 CONFLICT_006. The display name stays editable
        throughout.

        A legacy template's `definition`, `category` and `language` are editable only
        from status DRAFT, REJECTED or APPROVED. An edit to any of them on a legacy
        template in another state (PAUSED, DISABLED or REVOKED) is refused with 400
        VALIDATION_001 and the detail "Template (except display name) cannot be updated
        unless it is in draft or rejected status"; `name` stays editable in every state.
        `submit_for_review` on a PAUSED, DISABLED or REVOKED template is accepted and
        answers 200, but opens no review and does not move the status — only the
        reviewer can reinstate it.

        For DRAFT and REJECTED legacy templates, save edits first and request review
        separately. `submit_for_review: true` submits the stored version and can return
        200 without applying other edits. A change to the `definition`, `category` or
        `language` of an APPROVED legacy template is always submitted for review, also
        without `submit_for_review`: the template stops sending until it is approved
        again. An edit that cannot be submitted is refused, and the template keeps
        sending what was approved. A requested AUTHENTICATION category becomes UTILITY
        when the new or retained definition has a header.

        Protected onboarding templates can return 400 BUSINESS*030. Legacy display names
        reserve the `sent*` prefix.

        None of those status rules applies to an STL template: its draft is editable in
        any state, also while a version is in review, and what it sends changes only
        once a submitted version is approved.

        An STL template (`content_format: content`) takes `definition` as an STL
        document (an object with `stlVersion`, see stl.schema.json), and
        `channel_definitions` for channels with a document of their own (for example
        `rcs`; a null value takes it away). Either replaces the draft;
        `submit_for_review` then submits it as the next version, or answers the version
        already submitted when nothing changed. An STL document that is not valid
        answers 400 VALIDATION_001 with `details` keyed by the path inside it (for
        example `definition.buttons.0.url`, or `channel_definitions.rcs.body`). A
        document that fails that schema check writes nothing; a submit refused for
        readiness keeps the draft just saved (and `name`, `category` and `language`). An
        STL template's `language` can change at any time. WhatsApp takes it with the
        next submit, also when the content is unchanged, and keeps sending the approved
        version in its own language until WhatsApp approves the new one. An STL
        `definition` or `channel_definitions` on a legacy template answers 400
        VALIDATION_001, and a legacy `definition` on an STL template answers 409
        CONFLICT_026.

        Legacy definitions are deprecated and stop being accepted on 1 March 2027; write
        templates as STL (an object with `stlVersion`). A request whose `definition` is
        a legacy one is answered with the headers `Deprecation: true` and
        `Link: <https://sent.dm/stl/1.0/stl.schema.json>; rel="successor-version"`.

        Args:
          category: Template category: MARKETING, UTILITY, AUTHENTICATION When nonblank, use
              MARKETING, UTILITY or AUTHENTICATION.

          channel_definitions: STL documents of channels that send content of their own instead of definition,
              by channel name (for example sms). STL templates only; a null value takes that
              channel's own document away.

          definition: What a template sends: a legacy definition, or an STL document (an object with
              `stlVersion`).

          language: Template language code (e.g., en_US)

          name: Display name. Legacy templates reserve the sent\\__ prefix, ignoring leading
              whitespace and case.

          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          submit_for_review: Whether to submit the template for review after updating (default: false)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "Idempotency-Key": idempotency_key,
                    "x-profile-id": x_profile_id,
                }
            ),
            **(extra_headers or {}),
        }
        return self._put(
            path_template("/v3/templates/{id}", id=id),
            body=maybe_transform(
                {
                    "category": category,
                    "channel_definitions": channel_definitions,
                    "definition": definition,
                    "language": language,
                    "name": name,
                    "sandbox": sandbox,
                    "submit_for_review": submit_for_review,
                },
                template_update_params.TemplateUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseTemplate,
        )

    def list(
        self,
        *,
        category: Optional[str] | Omit = omit,
        created_by_agent_id: Optional[str] | Omit = omit,
        is_welcome_playground: Optional[bool] | Omit = omit,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        search: Optional[str] | Omit = omit,
        status: Optional[str] | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncTemplatesPage[TemplateListItem]:
        """
        Retrieves a paginated list of message templates for the authenticated customer.
        Supports filtering by status, category, and search term. Each template's
        `channel_statuses` says where it stands on each channel it was submitted for;
        `definition` is what the template sends now, null for a template written as
        content (STL) until a version is approved. `GET /v3/templates/{id}` has its
        versions and their content. `created_by_agent_id` lists the templates one agent
        created; `created_by_agent_id=none` lists the templates no agent created. Every
        caller, a deployed agent included, lists and can use every template of its
        account; the filter only narrows the list.

        Args:
          category: Optional category filter: MARKETING, UTILITY, AUTHENTICATION

          created_by_agent_id: Optional creator filter: an agent id lists the templates that agent created;
              `none` lists the templates no agent created, which every agent of the account
              can use.

          is_welcome_playground: Accepted and ignored. It used to filter on the welcome-playground marker inside
              a template's LOB details; that filter is gone and nothing reads this value, so
              sending it neither narrows nor widens the result. Retained only so a client
              still passing is_welcome_playground keeps binding instead of the request shape
              changing under it.

          page: Page number (1-indexed)

          page_size: Number of items per page

          search: Optional search term for filtering templates

          status: Optional status filter: APPROVED, PENDING, REJECTED

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"x-profile-id": x_profile_id}), **(extra_headers or {})}
        return self._get_api_list(
            "/v3/templates",
            page=SyncTemplatesPage[TemplateListItem],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "category": category,
                        "created_by_agent_id": created_by_agent_id,
                        "is_welcome_playground": is_welcome_playground,
                        "page": page,
                        "page_size": page_size,
                        "search": search,
                        "status": status,
                    },
                    template_list_params.TemplateListParams,
                ),
            ),
            model=TemplateListItem,
        )

    def delete(
        self,
        id: str,
        *,
        delete_from_meta: Optional[bool] | Omit = omit,
        sandbox: bool | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Soft-deletes a template and can remove its automatic profile copies.

        Protected
        onboarding and required auto-reply templates return 400 BUSINESS_030.
        `delete_from_meta: true` requests best-effort Meta cleanup, skipped for
        non-imported drafts and previously deleted templates. An STL template's Meta
        templates (one for each version registered with Meta) are deleted only with
        `delete_from_meta: true`; one another template still sends with (an account
        sharing the WhatsApp Business Account), or one Meta fails to delete, is left at
        Meta. A 204 confirms local deletion only.

        Args:
          delete_from_meta: Whether to also delete the template from WhatsApp/Meta (optional, defaults to
              false)

          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        extra_headers = {**strip_not_given({"x-profile-id": x_profile_id}), **(extra_headers or {})}
        return self._delete(
            path_template("/v3/templates/{id}", id=id),
            body=maybe_transform(
                {
                    "delete_from_meta": delete_from_meta,
                    "sandbox": sandbox,
                },
                template_delete_params.TemplateDeleteParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncTemplatesResource(AsyncAPIResource):
    """Reusable message bodies with named variables.

    A template is substituted at send time from the values you pass, so the copy lives here rather than in your application. WhatsApp templates additionally need Meta's approval before they can be sent, and a template's channel status reports where that stands — an approved SMS template and an unapproved WhatsApp one are the same template in two states.
    """

    @cached_property
    def with_raw_response(self) -> AsyncTemplatesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sentdm/sent-dm-python#accessing-raw-response-data-eg-headers
        """
        return AsyncTemplatesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncTemplatesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sentdm/sent-dm-python#with_streaming_response
        """
        return AsyncTemplatesResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        auto_create_for_sp: bool | Omit = omit,
        auto_reply_action: Optional[str] | Omit = omit,
        auto_reply_channel: Optional[str] | Omit = omit,
        auto_reply_keywords: Optional[SequenceNotStr[str]] | Omit = omit,
        auto_reply_number_type: Optional[str] | Omit = omit,
        auto_reply_sender: Optional[str] | Omit = omit,
        category: Optional[str] | Omit = omit,
        channel_definitions: Optional[Dict[str, Optional[object]]] | Omit = omit,
        creation_source: Optional[str] | Omit = omit,
        definition: AnyTemplateDefinitionParam | Omit = omit,
        language: Optional[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        sandbox: bool | Omit = omit,
        submit_for_review: bool | Omit = omit,
        idempotency_key: str | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseTemplate:
        """Creates a new message template with header, body, footer, and buttons.

        The
        template can be submitted for review immediately or saved as draft for later
        submission. `name` is optional: when omitted or blank, a name is generated from
        the template's content. It can be changed afterwards with
        `PUT /v3/templates/{id}`. `definition` is either a legacy definition or an STL
        document (an object with `stlVersion`, see stl.schema.json). An STL template
        left without `name` or `language` (or with `language` set to `AUTO`) gets them
        from its text, and one left without `category` gets one too; its optional
        `channel_definitions` gives channels STL documents of their own (for example
        `sms`), and `submit_for_review` submits it. It answers `content_format: content`
        with the STL under `pending` until a version is approved. An STL template's
        `language` can be changed with `PUT /v3/templates/{id}`; WhatsApp takes it with
        the next version submitted. An STL document that is not valid answers 400
        VALIDATION_001 with `details` keyed by the path inside it (for example
        `definition.buttons.0.url`, or `channel_definitions.sms.body` for a channel's
        own). `created_by_agent_id` in the answer is read-only and not a request field:
        Sent sets it to the deployed agent whose conversation creates the template (or
        to the agent the Composer is building), and to null for anyone else. It is a
        label, not a limit: every agent of the account can see and use every template.

        To create an auto-reply, the fixed answer to a keyword a contact sends, set
        `auto_reply_action` and give `auto_reply_keywords`. A template created without
        `auto_reply_action` is an ordinary one: it never answers a keyword, whatever its
        name or text says, and cannot be turned into an auto-reply afterwards. An
        auto-reply takes a legacy `definition` only (for example
        `{"body": {"multiChannel": {"type": "text", "template": "We are open 9 to 5."}}}`),
        its text cannot use variables, and it is reviewed by Sent on every channel once
        submitted and answers only when approved. Left without `name` it is called
        `Auto-Reply (ACTION)`, for example `Auto-Reply (HELP)`, and left without
        `category` it is `UTILITY`. The advice below to write templates as STL is not
        for auto-replies yet.

        Legacy definitions are deprecated and stop being accepted on 1 March 2027; write
        templates as STL (an object with `stlVersion`). A request whose `definition` is
        a legacy one is answered with the headers `Deprecation: true` and
        `Link: <https://sent.dm/stl/1.0/stl.schema.json>; rel="successor-version"`.

        Args:
          auto_create_for_sp: Create this template automatically on every sender profile of the organization,
              now and in future (default: false). Accepted only from an organization that has
              been enabled for it, and only at creation — it cannot be changed afterwards.

          auto_reply_action: Makes this template an auto-reply: the category of keyword it answers. `OPT_OUT`
              (STOP), `OPT_IN` (START), `HELP`, or `OTHER` for keywords of your own. Leave it
              out for an ordinary template, which never answers a keyword. Set at creation
              only. An auto-reply is written as a legacy `definition`, not an STL document,
              and its text cannot use variables: a keyword supplies no values.

          auto_reply_channel: Where the auto-reply applies: `sms`, `whatsapp` or `rcs`. Left out, it answers
              on the whole account. Set at creation only. Only with `auto_reply_action`.

          auto_reply_keywords: The words that trigger the auto-reply (for example `["HOURS", "OPEN"]`), matched
              on the whole message in any case. Required unless `auto_reply_channel` is given
              with `OPT_OUT`, `OPT_IN` or `HELP`, which then default to their standard words.
              On the whole account those standard words belong to Sent's default replies,
              which are added first when the account has none yet: edit the default with
              `PUT /v3/templates/{id}` to change what it says, or give words of your own here.
              Letters, digits, spaces, hyphens and underscores, up to 50 characters each and
              500 together. Only with `auto_reply_action`.

          auto_reply_number_type: Narrows an `sms` auto-reply to one type of number: `SHORT_CODE`,
              `SHORT_CODE_SHARED`, `TOLL_FREE`, `TEN_DLC`, `LOCAL`, `NATIONAL` or `MOBILE`.
              Only with `auto_reply_channel` `sms`.

          auto_reply_sender: Narrows an `sms` auto-reply to one number or short code the account holds (for
              example `+15550100200`). Only with `auto_reply_channel` `sms`.

          category: Template category: MARKETING, UTILITY, AUTHENTICATION (optional, auto-detected
              if not provided; an auto-reply is UTILITY) When nonblank, use MARKETING, UTILITY
              or AUTHENTICATION.

          channel_definitions: STL documents of channels that send content of their own instead of definition,
              by channel name (for example sms). Only with an STL definition; a null value
              gives that channel nothing of its own.

          creation_source: Reserved after trimming, ignoring case: from-org-template,
              from-inherited-template, from-agent and from-mcp.

          definition: What a template sends: a legacy definition, or an STL document (an object with
              `stlVersion`).

          language: Template language code (e.g., en_US) (optional, auto-detected if not provided)

          name: Template display name (optional). When omitted or blank, a name is generated
              from the template's content, and an auto-reply is called `Auto-Reply (ACTION)`,
              for example `Auto-Reply (HELP)`. It can be changed afterwards with PUT
              /v3/templates/{id}. Up to 255 characters after trimming.

          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          submit_for_review: Whether to submit the template for review after creation (default: false)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {
            **strip_not_given(
                {
                    "Idempotency-Key": idempotency_key,
                    "x-profile-id": x_profile_id,
                }
            ),
            **(extra_headers or {}),
        }
        return await self._post(
            "/v3/templates",
            body=await async_maybe_transform(
                {
                    "auto_create_for_sp": auto_create_for_sp,
                    "auto_reply_action": auto_reply_action,
                    "auto_reply_channel": auto_reply_channel,
                    "auto_reply_keywords": auto_reply_keywords,
                    "auto_reply_number_type": auto_reply_number_type,
                    "auto_reply_sender": auto_reply_sender,
                    "category": category,
                    "channel_definitions": channel_definitions,
                    "creation_source": creation_source,
                    "definition": definition,
                    "language": language,
                    "name": name,
                    "sandbox": sandbox,
                    "submit_for_review": submit_for_review,
                },
                template_create_params.TemplateCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseTemplate,
        )

    async def retrieve(
        self,
        id: str,
        *,
        version: Optional[int] | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseTemplate:
        """Retrieves a specific template by its ID.

        `status` and `definition` describe what
        the template sends now; for a template written as content (STL,
        `content_format: content`), `definition` is the STL document, null until a
        version is approved. `versions` lists the latest version and each older one a
        channel still needs, newest first, with its content and its review on each
        channel: `live` says which version a channel sends, and `reviewer` who a channel
        in review is waiting on (`meta` or `sent`). An edit not submitted yet is listed
        as `DRAFT`. The `version` query parameter returns that version alone in
        `versions` (404 when the template has no such version, 400 for a number below
        1). A legacy template keeps no earlier versions and lists the current one as
        version 1. Example:
        `"definition": { "stlVersion": "1.0", "body": "Your order shipped" }`.

        Args:
          version: The one version to return in versions, a number from 1. Without it, the latest
              version and each older one a channel still needs. A legacy template has version
              1 only.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {**strip_not_given({"x-profile-id": x_profile_id}), **(extra_headers or {})}
        return await self._get(
            path_template("/v3/templates/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"version": version}, template_retrieve_params.TemplateRetrieveParams
                ),
            ),
            cast_to=APIResponseTemplate,
        )

    async def update(
        self,
        id: str,
        *,
        category: Optional[str] | Omit = omit,
        channel_definitions: Optional[Dict[str, Optional[object]]] | Omit = omit,
        definition: Optional[AnyTemplateDefinitionParam] | Omit = omit,
        language: Optional[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        sandbox: bool | Omit = omit,
        submit_for_review: bool | Omit = omit,
        idempotency_key: str | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseTemplate:
        """
        Updates an existing template's name, category, language, definition, or submits
        it for review. `created_by_agent_id` is read-only: no update changes it. While a
        legacy template is in review (status PENDING, or any channel awaiting a verdict)
        its definition, category and language are frozen and a resubmission is refused —
        those requests answer 409 CONFLICT_006. The display name stays editable
        throughout.

        A legacy template's `definition`, `category` and `language` are editable only
        from status DRAFT, REJECTED or APPROVED. An edit to any of them on a legacy
        template in another state (PAUSED, DISABLED or REVOKED) is refused with 400
        VALIDATION_001 and the detail "Template (except display name) cannot be updated
        unless it is in draft or rejected status"; `name` stays editable in every state.
        `submit_for_review` on a PAUSED, DISABLED or REVOKED template is accepted and
        answers 200, but opens no review and does not move the status — only the
        reviewer can reinstate it.

        For DRAFT and REJECTED legacy templates, save edits first and request review
        separately. `submit_for_review: true` submits the stored version and can return
        200 without applying other edits. A change to the `definition`, `category` or
        `language` of an APPROVED legacy template is always submitted for review, also
        without `submit_for_review`: the template stops sending until it is approved
        again. An edit that cannot be submitted is refused, and the template keeps
        sending what was approved. A requested AUTHENTICATION category becomes UTILITY
        when the new or retained definition has a header.

        Protected onboarding templates can return 400 BUSINESS*030. Legacy display names
        reserve the `sent*` prefix.

        None of those status rules applies to an STL template: its draft is editable in
        any state, also while a version is in review, and what it sends changes only
        once a submitted version is approved.

        An STL template (`content_format: content`) takes `definition` as an STL
        document (an object with `stlVersion`, see stl.schema.json), and
        `channel_definitions` for channels with a document of their own (for example
        `rcs`; a null value takes it away). Either replaces the draft;
        `submit_for_review` then submits it as the next version, or answers the version
        already submitted when nothing changed. An STL document that is not valid
        answers 400 VALIDATION_001 with `details` keyed by the path inside it (for
        example `definition.buttons.0.url`, or `channel_definitions.rcs.body`). A
        document that fails that schema check writes nothing; a submit refused for
        readiness keeps the draft just saved (and `name`, `category` and `language`). An
        STL template's `language` can change at any time. WhatsApp takes it with the
        next submit, also when the content is unchanged, and keeps sending the approved
        version in its own language until WhatsApp approves the new one. An STL
        `definition` or `channel_definitions` on a legacy template answers 400
        VALIDATION_001, and a legacy `definition` on an STL template answers 409
        CONFLICT_026.

        Legacy definitions are deprecated and stop being accepted on 1 March 2027; write
        templates as STL (an object with `stlVersion`). A request whose `definition` is
        a legacy one is answered with the headers `Deprecation: true` and
        `Link: <https://sent.dm/stl/1.0/stl.schema.json>; rel="successor-version"`.

        Args:
          category: Template category: MARKETING, UTILITY, AUTHENTICATION When nonblank, use
              MARKETING, UTILITY or AUTHENTICATION.

          channel_definitions: STL documents of channels that send content of their own instead of definition,
              by channel name (for example sms). STL templates only; a null value takes that
              channel's own document away.

          definition: What a template sends: a legacy definition, or an STL document (an object with
              `stlVersion`).

          language: Template language code (e.g., en_US)

          name: Display name. Legacy templates reserve the sent\\__ prefix, ignoring leading
              whitespace and case.

          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          submit_for_review: Whether to submit the template for review after updating (default: false)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "Idempotency-Key": idempotency_key,
                    "x-profile-id": x_profile_id,
                }
            ),
            **(extra_headers or {}),
        }
        return await self._put(
            path_template("/v3/templates/{id}", id=id),
            body=await async_maybe_transform(
                {
                    "category": category,
                    "channel_definitions": channel_definitions,
                    "definition": definition,
                    "language": language,
                    "name": name,
                    "sandbox": sandbox,
                    "submit_for_review": submit_for_review,
                },
                template_update_params.TemplateUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseTemplate,
        )

    def list(
        self,
        *,
        category: Optional[str] | Omit = omit,
        created_by_agent_id: Optional[str] | Omit = omit,
        is_welcome_playground: Optional[bool] | Omit = omit,
        page: int | Omit = omit,
        page_size: int | Omit = omit,
        search: Optional[str] | Omit = omit,
        status: Optional[str] | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[TemplateListItem, AsyncTemplatesPage[TemplateListItem]]:
        """
        Retrieves a paginated list of message templates for the authenticated customer.
        Supports filtering by status, category, and search term. Each template's
        `channel_statuses` says where it stands on each channel it was submitted for;
        `definition` is what the template sends now, null for a template written as
        content (STL) until a version is approved. `GET /v3/templates/{id}` has its
        versions and their content. `created_by_agent_id` lists the templates one agent
        created; `created_by_agent_id=none` lists the templates no agent created. Every
        caller, a deployed agent included, lists and can use every template of its
        account; the filter only narrows the list.

        Args:
          category: Optional category filter: MARKETING, UTILITY, AUTHENTICATION

          created_by_agent_id: Optional creator filter: an agent id lists the templates that agent created;
              `none` lists the templates no agent created, which every agent of the account
              can use.

          is_welcome_playground: Accepted and ignored. It used to filter on the welcome-playground marker inside
              a template's LOB details; that filter is gone and nothing reads this value, so
              sending it neither narrows nor widens the result. Retained only so a client
              still passing is_welcome_playground keeps binding instead of the request shape
              changing under it.

          page: Page number (1-indexed)

          page_size: Number of items per page

          search: Optional search term for filtering templates

          status: Optional status filter: APPROVED, PENDING, REJECTED

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"x-profile-id": x_profile_id}), **(extra_headers or {})}
        return self._get_api_list(
            "/v3/templates",
            page=AsyncTemplatesPage[TemplateListItem],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "category": category,
                        "created_by_agent_id": created_by_agent_id,
                        "is_welcome_playground": is_welcome_playground,
                        "page": page,
                        "page_size": page_size,
                        "search": search,
                        "status": status,
                    },
                    template_list_params.TemplateListParams,
                ),
            ),
            model=TemplateListItem,
        )

    async def delete(
        self,
        id: str,
        *,
        delete_from_meta: Optional[bool] | Omit = omit,
        sandbox: bool | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Soft-deletes a template and can remove its automatic profile copies.

        Protected
        onboarding and required auto-reply templates return 400 BUSINESS_030.
        `delete_from_meta: true` requests best-effort Meta cleanup, skipped for
        non-imported drafts and previously deleted templates. An STL template's Meta
        templates (one for each version registered with Meta) are deleted only with
        `delete_from_meta: true`; one another template still sends with (an account
        sharing the WhatsApp Business Account), or one Meta fails to delete, is left at
        Meta. A 204 confirms local deletion only.

        Args:
          delete_from_meta: Whether to also delete the template from WhatsApp/Meta (optional, defaults to
              false)

          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        extra_headers = {**strip_not_given({"x-profile-id": x_profile_id}), **(extra_headers or {})}
        return await self._delete(
            path_template("/v3/templates/{id}", id=id),
            body=await async_maybe_transform(
                {
                    "delete_from_meta": delete_from_meta,
                    "sandbox": sandbox,
                },
                template_delete_params.TemplateDeleteParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class TemplatesResourceWithRawResponse:
    def __init__(self, templates: TemplatesResource) -> None:
        self._templates = templates

        self.create = to_raw_response_wrapper(
            templates.create,
        )
        self.retrieve = to_raw_response_wrapper(
            templates.retrieve,
        )
        self.update = to_raw_response_wrapper(
            templates.update,
        )
        self.list = to_raw_response_wrapper(
            templates.list,
        )
        self.delete = to_raw_response_wrapper(
            templates.delete,
        )


class AsyncTemplatesResourceWithRawResponse:
    def __init__(self, templates: AsyncTemplatesResource) -> None:
        self._templates = templates

        self.create = async_to_raw_response_wrapper(
            templates.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            templates.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            templates.update,
        )
        self.list = async_to_raw_response_wrapper(
            templates.list,
        )
        self.delete = async_to_raw_response_wrapper(
            templates.delete,
        )


class TemplatesResourceWithStreamingResponse:
    def __init__(self, templates: TemplatesResource) -> None:
        self._templates = templates

        self.create = to_streamed_response_wrapper(
            templates.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            templates.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            templates.update,
        )
        self.list = to_streamed_response_wrapper(
            templates.list,
        )
        self.delete = to_streamed_response_wrapper(
            templates.delete,
        )


class AsyncTemplatesResourceWithStreamingResponse:
    def __init__(self, templates: AsyncTemplatesResource) -> None:
        self._templates = templates

        self.create = async_to_streamed_response_wrapper(
            templates.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            templates.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            templates.update,
        )
        self.list = async_to_streamed_response_wrapper(
            templates.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            templates.delete,
        )
