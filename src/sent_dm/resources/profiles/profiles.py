# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import typing_extensions
from typing import Optional

import httpx

from ...types import (
    profile_create_params,
    profile_delete_params,
    profile_update_params,
    profile_complete_params,
)
from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, strip_not_given, async_maybe_transform
from ..._compat import cached_property
from .campaigns import (
    CampaignsResource,
    AsyncCampaignsResource,
    CampaignsResourceWithRawResponse,
    AsyncCampaignsResourceWithRawResponse,
    CampaignsResourceWithStreamingResponse,
    AsyncCampaignsResourceWithStreamingResponse,
)
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.payment_details_param import PaymentDetailsParam
from ...types.brands_brand_data_param import BrandsBrandDataParam
from ...types.billing_contact_info_param import BillingContactInfoParam
from ...types.api_response_of_profiles_list import APIResponseOfProfilesList
from ...types.api_response_of_profile_detail import APIResponseOfProfileDetail
from ...types.api_response_of_profile_completion_result import APIResponseOfProfileCompletionResult

__all__ = ["ProfilesResource", "AsyncProfilesResource"]


class ProfilesResource(SyncAPIResource):
    """**Deprecated — use Sender Profiles.**

    The original profile resource, kept because it has live callers. It still works, and its replacement is `/v3/sender-profiles`, which takes the identity and the campaign in one call instead of across three.

    New integrations should not start here.
    """

    @cached_property
    def campaigns(self) -> CampaignsResource:
        """**Deprecated — use Sender Profiles.**

        The original profile resource, kept because it has live callers. It still works, and its replacement is `/v3/sender-profiles`, which takes the identity and the campaign in one call instead of across three.

        New integrations should not start here.
        """
        return CampaignsResource(self._client)

    @cached_property
    def with_raw_response(self) -> ProfilesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sentdm/sent-dm-python#accessing-raw-response-data-eg-headers
        """
        return ProfilesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ProfilesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sentdm/sent-dm-python#with_streaming_response
        """
        return ProfilesResourceWithStreamingResponse(self)

    @typing_extensions.deprecated("deprecated")
    def create(
        self,
        *,
        allow_contact_sharing: Optional[bool] | Omit = omit,
        allow_template_sharing: Optional[bool] | Omit = omit,
        billing_contact: Optional[BillingContactInfoParam] | Omit = omit,
        billing_model: Optional[str] | Omit = omit,
        brand: Optional[BrandsBrandDataParam] | Omit = omit,
        description: Optional[str] | Omit = omit,
        icon: Optional[str] | Omit = omit,
        inherit_contacts: Optional[bool] | Omit = omit,
        inherit_tcr_brand: Optional[bool] | Omit = omit,
        inherit_tcr_campaign: Optional[bool] | Omit = omit,
        inherit_templates: Optional[bool] | Omit = omit,
        name: str | Omit = omit,
        payment_details: Optional[PaymentDetailsParam] | Omit = omit,
        sandbox: bool | Omit = omit,
        short_name: Optional[str] | Omit = omit,
        whatsapp_business_account: Optional[profile_create_params.WhatsappBusinessAccount] | Omit = omit,
        idempotency_key: str | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseOfProfileDetail:
        """
        **Deprecated.** This endpoint is replaced by `/v3/sender-profiles` and will be
        removed in a future release. New integrations should use `/v3/sender-profiles`,
        which models a profile's markets, compliance, brand, campaigns and billing
        explicitly.

        Creates a new sender profile within an organization. Profiles represent
        different brands, departments, or use cases, each with their own messaging
        configuration and settings. Requires admin role in the organization: a signed-in
        admin, or an API key issued with the admin role.

        ## WhatsApp Business Account

        To connect WhatsApp, provide `whatsapp_business_account` with `waba_id` and
        `access_token`. You can also supply `phone_number_id` for an existing number.
        Obtain these from Meta Business Manager by creating a System User with
        `whatsapp_business_messaging` and `whatsapp_business_management` permissions.
        With a number, Sent’s Meta app must be subscribed to the account’s webhooks:
        Sent subscribes it with your `access_token`, which has to be issued for Sent’s
        app. The request fails when the subscription cannot be confirmed.

        Omit the object to create a profile without WhatsApp. The organization’s account
        is never inherited. Only creation with credentials returns a live `waba_id`.
        Profile reads and updates omit it. Sandbox creation can return a placeholder ID.

        ## Brand

        Include the optional `brand` field to create the brand for this profile at the
        same time. Cannot be used when `inherit_tcr_brand` is `true`.

        ## Payment Details

        `billing_model` defaults to `profile`. Explicit `profile` and
        `profile_and_organization` require `billing_contact` for validation. This legacy
        route does not save an invoice recipient or register a card. Omit
        `payment_details` and manage payment methods in the dashboard.

        Args:
          allow_contact_sharing: Deprecated. Accepted and ignored. Contact and template sharing between sender
              profiles is gone — a profile sees only what it owns, and the organization still
              sees all of its profiles' contacts and templates through read-time widening. The
              four columns behind these flags were dropped by M260720120000.

              Bound rather than dropped so the properties survive on the wire and in a
              generated client: an SDK that assigns them keeps compiling, which is the
              compatibility this exists for. Deliberately not refused either — a 400 would
              break an integration that is otherwise working, and the capability they ask for
              is gone either way. Same rule as SendingPhoneNumberProfileId.

              The read is what makes this survivable: every profile reports all four as false,
              so a caller that checks its own write can see it did not take. Requests carrying
              one are logged, so we can tell when nobody sends them any more and the fields
              can go for real.

          billing_contact: Legacy contact validated on explicit profile billing selections at creation and
              on switches to profile billing. Supplying a contact does not update invoice
              delivery.

          billing_model: Omission defaults to profile without requiring billing_contact. Explicit profile
              or profile_and_organization requires billing_contact. Use organization for
              organization billing.

          brand: Brand and KYC data grouped into contact, business, and compliance sections

          description: Profile description (optional)

          icon: HTTP or HTTPS icon URL. On PATCH, an empty string clears it.

          inherit_tcr_brand: Whether this profile inherits TCR brand from organization (default: false)

          inherit_tcr_campaign: Whether this profile inherits TCR campaign from organization (default: false)

          name: Profile name (required)

          payment_details: Deprecated. Omit this field. No card is registered or forwarded to a payment
              processor.

          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          short_name: Profile short name/abbreviation (optional). Must be 3–11 characters, contain
              only letters, numbers, and spaces, and include at least one letter. Example:
              "SALES", "Mkt 2", "Support1".

          whatsapp_business_account: Direct WhatsApp Business Account credentials for a profile. An omitted account
              leaves WhatsApp unconfigured; it is never inherited. Credentials must be
              obtained from Meta Business Manager by creating a System User with
              whatsapp_business_messaging and whatsapp_business_management scopes.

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
            "/v3/profiles",
            body=maybe_transform(
                {
                    "allow_contact_sharing": allow_contact_sharing,
                    "allow_template_sharing": allow_template_sharing,
                    "billing_contact": billing_contact,
                    "billing_model": billing_model,
                    "brand": brand,
                    "description": description,
                    "icon": icon,
                    "inherit_contacts": inherit_contacts,
                    "inherit_tcr_brand": inherit_tcr_brand,
                    "inherit_tcr_campaign": inherit_tcr_campaign,
                    "inherit_templates": inherit_templates,
                    "name": name,
                    "payment_details": payment_details,
                    "sandbox": sandbox,
                    "short_name": short_name,
                    "whatsapp_business_account": whatsapp_business_account,
                },
                profile_create_params.ProfileCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseOfProfileDetail,
        )

    @typing_extensions.deprecated("deprecated")
    def retrieve(
        self,
        profile_id: str,
        *,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseOfProfileDetail:
        """
        **Deprecated.** This endpoint is replaced by `/v3/sender-profiles` and will be
        removed in a future release. New integrations should use `/v3/sender-profiles`,
        which models a profile's markets, compliance, brand, campaigns and billing
        explicitly.

        Retrieves detailed information about a specific sender profile within an
        organization, including brand and KYC information if a brand has been
        configured.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not profile_id:
            raise ValueError(f"Expected a non-empty value for `profile_id` but received {profile_id!r}")
        extra_headers = {**strip_not_given({"x-profile-id": x_profile_id}), **(extra_headers or {})}
        return self._get(
            path_template("/v3/profiles/{profile_id}", profile_id=profile_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseOfProfileDetail,
        )

    @typing_extensions.deprecated("deprecated")
    def update(
        self,
        profile_id: str,
        *,
        allow_contact_sharing: Optional[bool] | Omit = omit,
        allow_number_change_during_onboarding: Optional[bool] | Omit = omit,
        allow_template_sharing: Optional[bool] | Omit = omit,
        billing_contact: Optional[BillingContactInfoParam] | Omit = omit,
        billing_model: Optional[str] | Omit = omit,
        brand: Optional[BrandsBrandDataParam] | Omit = omit,
        description: Optional[str] | Omit = omit,
        icon: Optional[str] | Omit = omit,
        inherit_contacts: Optional[bool] | Omit = omit,
        inherit_tcr_brand: Optional[bool] | Omit = omit,
        inherit_tcr_campaign: Optional[bool] | Omit = omit,
        inherit_templates: Optional[bool] | Omit = omit,
        name: Optional[str] | Omit = omit,
        payment_details: Optional[PaymentDetailsParam] | Omit = omit,
        sandbox: bool | Omit = omit,
        sending_phone_number: Optional[str] | Omit = omit,
        sending_phone_number_profile_id: Optional[str] | Omit = omit,
        sending_whatsapp_number_profile_id: Optional[str] | Omit = omit,
        short_name: Optional[str] | Omit = omit,
        whatsapp_phone_number: Optional[str] | Omit = omit,
        idempotency_key: str | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseOfProfileDetail:
        """
        **Deprecated.** This endpoint is replaced by `/v3/sender-profiles` and will be
        removed in a future release. New integrations should use `/v3/sender-profiles`,
        which models a profile's markets, compliance, brand, campaigns and billing
        explicitly.

        Updates a profile's configuration and settings. Requires admin role in the
        organization: a signed-in admin, or an API key issued with the admin role.
        Supply at least one supported change. An SMS number can be changed on its own.
        Number transfers involve separate operations. If release or association fails,
        other profile edits may already be saved and the old number may have been
        released. Check assignments before retrying. Replace an existing US SMS sender
        with a US number. Without a US sender, a first non-US assignment adds a sender
        in that market and `sending_phone_number` stays null. Check
        `GET /v3/channels/sms` for market senders. A number being released cannot be the
        final sender on the other channel. A WhatsApp-only change cannot release a
        number used by SMS in any market, MMS or voice. Configure WhatsApp on the
        profile before assigning a WhatsApp number. Changing the number clears its old
        Meta phone number ID. The new number needs registration before it can send. An
        empty `sending_phone_number` releases the current US sender when paired with
        another supported edit. Empty input alone returns 400. Whitespace alone is
        ignored. Set `short_name` to `""` to clear it. Omission, null and
        whitespace-only input leave it unchanged.

        ## Brand Management

        Include the optional `brand` field to create or update the brand associated with
        this profile. The brand holds KYC and TCR compliance data (legal business info,
        contact details, messaging vertical). Once a brand has been submitted to TCR it
        cannot be modified. Setting `inherit_tcr_brand: true` and providing `brand` in
        the same request is not allowed.

        ## Payment Details

        Only `billing_model` changes billing. Switching to `profile` or
        `profile_and_organization` requires `billing_contact`. It is validated for
        compatibility but does not change the invoice recipient. A change of payer
        returns `400` while the current payer has a negative balance. Sandbox checks
        billing transitions only for an existing profile you administer in this
        organization, and does not check the payer's balance: a change it accepts can
        still return `400` live. A request with only `billing_contact` returns `400`. Do
        not send `payment_details`: this route does not register a card. Manage payment
        methods in the dashboard.

        ## Deprecated fields

        `sending_phone_number_profile_id` and `sending_whatsapp_number_profile_id` are
        **accepted and ignored**. Sender borrowing is gone: a profile cannot send from
        another profile's number, because two profiles behind one sender makes an
        inbound reply and a delivery receipt ambiguous about whose they are.

        Neither field counts as a change. Sending only retired fields returns `400`.
        Both read back as `null`.

        Give the profile a sender of its own instead — `POST /v3/channels/sms` or
        `POST /v3/channels/whatsapp`, sent with the `x-profile-id` header naming it.

        Args:
          allow_contact_sharing: Deprecated. Accepted and ignored. Contact and template sharing between sender
              profiles is gone — a profile sees only what it owns, and the organization still
              sees all of its profiles' contacts and templates through read-time widening. The
              four columns behind these flags were dropped by M260720120000.

              Retired the same way as SendingPhoneNumberProfileId, and for the same reason:
              the properties stay bound so an SDK that assigns them keeps compiling, and a 400
              would break a working integration over a capability that is gone regardless.
              Every profile reports all four as false, so a caller that checks its own write
              can see it did not take.

          allow_number_change_during_onboarding: Whether number changes are allowed during onboarding (optional)

          billing_contact: Legacy contact validated on explicit profile billing selections at creation and
              on switches to profile billing. Supplying a contact does not update invoice
              delivery.

          billing_model: Billing model: profile, organization, or profile_and_organization (optional).
              Switching to either profile billing model requires billing_contact.

              - "organization": the organization's billing details are used; no profile-level
                billing info needed.
              - "profile": the profile is billed independently.
              - "profile_and_organization": the profile is billed first with the organization
                as fallback.

          brand: Brand and KYC data grouped into contact, business, and compliance sections

          description: Profile description (optional)

          icon: HTTP or HTTPS icon URL. On PATCH, an empty string clears it.

          inherit_tcr_brand: Whether this profile inherits TCR brand from organization (optional)

          inherit_tcr_campaign: Whether this profile inherits TCR campaign from organization (optional)

          name: Profile name (optional)

          payment_details: Deprecated. Omit this field. No card is registered or forwarded to a payment
              processor.

          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          sending_phone_number: Direct phone number for SMS sending (optional). Replace a US sender with another
              US number. With no US sender, a first non-US assignment appears in GET
              /v3/channels/sms and leaves the profile's US sending_phone_number null. An empty
              string alongside another supported edit releases the current US sender. Empty
              input alone returns 400. Omission, null and whitespace leave the number
              unchanged.

          sending_phone_number_profile_id: Deprecated. Accepted and ignored. Sender borrowing is gone: a profile cannot
              send from another profile's SMS number. This field reads back as null. A request
              with only retired fields returns 400.

              Give the profile a sender of its own instead: POST /v3/channels/sms with the
              x-profile-id header naming it.

          short_name: Set to an empty string to clear. Omit or send null to leave unchanged. A new
              name must be 3–11 ASCII letters, digits and spaces, including at least one
              letter. Whitespace alone is ignored.

          whatsapp_phone_number: Direct phone number for WhatsApp sending (optional). An empty string clears it.
              The profile changes after the inventory transfer succeeds. A replacement needs
              its own Meta registration before it can send.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not profile_id:
            raise ValueError(f"Expected a non-empty value for `profile_id` but received {profile_id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "Idempotency-Key": idempotency_key,
                    "x-profile-id": x_profile_id,
                }
            ),
            **(extra_headers or {}),
        }
        return self._patch(
            path_template("/v3/profiles/{profile_id}", profile_id=profile_id),
            body=maybe_transform(
                {
                    "allow_contact_sharing": allow_contact_sharing,
                    "allow_number_change_during_onboarding": allow_number_change_during_onboarding,
                    "allow_template_sharing": allow_template_sharing,
                    "billing_contact": billing_contact,
                    "billing_model": billing_model,
                    "brand": brand,
                    "description": description,
                    "icon": icon,
                    "inherit_contacts": inherit_contacts,
                    "inherit_tcr_brand": inherit_tcr_brand,
                    "inherit_tcr_campaign": inherit_tcr_campaign,
                    "inherit_templates": inherit_templates,
                    "name": name,
                    "payment_details": payment_details,
                    "sandbox": sandbox,
                    "sending_phone_number": sending_phone_number,
                    "sending_phone_number_profile_id": sending_phone_number_profile_id,
                    "sending_whatsapp_number_profile_id": sending_whatsapp_number_profile_id,
                    "short_name": short_name,
                    "whatsapp_phone_number": whatsapp_phone_number,
                },
                profile_update_params.ProfileUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseOfProfileDetail,
        )

    @typing_extensions.deprecated("deprecated")
    def list(
        self,
        *,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseOfProfilesList:
        """
        **Deprecated.** This endpoint is replaced by `/v3/sender-profiles` and will be
        removed in a future release. New integrations should use `/v3/sender-profiles`,
        which models a profile's markets, compliance, brand, campaigns and billing
        explicitly.

        Retrieves all sender profiles within an organization, including brand
        information for each profile. Profiles represent different brands, departments,
        or use cases within an organization, each with their own messaging
        configuration. When authenticated as a specific sender profile, only that
        profile is returned.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"x-profile-id": x_profile_id}), **(extra_headers or {})}
        return self._get(
            "/v3/profiles",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseOfProfilesList,
        )

    @typing_extensions.deprecated("deprecated")
    def delete(
        self,
        profile_id: str,
        *,
        sandbox: bool | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        **Deprecated.** This endpoint is replaced by `/v3/sender-profiles` and will be
        removed in a future release. New integrations should use `/v3/sender-profiles`,
        which models a profile's markets, compliance, brand, campaigns and billing
        explicitly.

        Soft deletes a sender profile. The profile will be marked as deleted but data is
        retained. Resource cleanup is best effort. Numbers may remain assigned. WhatsApp
        deregistration is attempted only for the last live account using the number.
        Requires admin role in the organization: a signed-in admin, or an API key issued
        with the admin role.

        A number it holds that your WhatsApp Business Account still carries refuses the
        delete with a `409 CONFLICT_012`, and nothing is deleted: the number would
        return to our shared inventory while Meta still routes WhatsApp to it, and only
        you can take it off the account — deregister **and** delete it in WhatsApp
        Manager, then try again. A `409 CONFLICT_013` means the account could not be
        read, so we cannot tell.

        Args:
          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not profile_id:
            raise ValueError(f"Expected a non-empty value for `profile_id` but received {profile_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        extra_headers = {**strip_not_given({"x-profile-id": x_profile_id}), **(extra_headers or {})}
        return self._delete(
            path_template("/v3/profiles/{profile_id}", profile_id=profile_id),
            body=maybe_transform({"sandbox": sandbox}, profile_delete_params.ProfileDeleteParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    @typing_extensions.deprecated("deprecated")
    def complete(
        self,
        profile_id: str,
        *,
        web_hook_url: str,
        sandbox: bool | Omit = omit,
        idempotency_key: str | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseOfProfileCompletionResult:
        """
        **Deprecated.** This endpoint is replaced by `/v3/sender-profiles` and will be
        removed in a future release. New integrations should use `/v3/sender-profiles`,
        which models a profile's markets, compliance, brand, campaigns and billing
        explicitly.

        Checks setup prerequisites in order. A failure returns 400 at that step; correct
        it and retry to check the remaining steps. An already onboarded profile that
        passes the initial checks returns 200. Otherwise a successful request returns
        202 and starts background provisioning. Sent attempts to report the outcome to
        `webHookUrl`. A 202 does not guarantee activation or callback delivery.

        Requires admin role: a signed-in admin, or an API key issued with the admin
        role. The key can be the organization's or the profile's own, and its account
        must be an admin or owner of the profile, or of the organization it belongs to.
        The key a new profile is issued is a developer key and is refused.

        Live setup checks the following prerequisites. The last check applies only to
        profiles that still need onboarding. Sandbox returns a simulated 202 after
        access checks and skips provisioning.

        - Profile must have a name, short name, and description (short name max 50
          characters, description max 5000)
        - webHookUrl must be supplied on the request
        - A KYC form submission is required
        - A brand is required, either on the profile or inherited from the parent
          organization
        - TCR applications must have at least one campaign, own or inherited
        - Main destinations outside the US must satisfy the applicable document groups
        - TCR applications must state whether they inherit the organization's TCR brand
          and campaign

        Outcome:

        - Successful onboarding sets the profile's public status to `approved`. Check
          the brand, campaigns and channels separately for registration and
          availability.
        - A profile can complete setup without WhatsApp.
        - If the callback does not arrive, read the profile before retrying. A failed
          attempt can leave some setup steps complete.

        Args:
          web_hook_url: Public HTTPS callback. Local and private destinations, numeric host shortcuts
              and restricted ports are rejected.

          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not profile_id:
            raise ValueError(f"Expected a non-empty value for `profile_id` but received {profile_id!r}")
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
            path_template("/v3/profiles/{profile_id}/complete", profile_id=profile_id),
            body=maybe_transform(
                {
                    "web_hook_url": web_hook_url,
                    "sandbox": sandbox,
                },
                profile_complete_params.ProfileCompleteParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseOfProfileCompletionResult,
        )


class AsyncProfilesResource(AsyncAPIResource):
    """**Deprecated — use Sender Profiles.**

    The original profile resource, kept because it has live callers. It still works, and its replacement is `/v3/sender-profiles`, which takes the identity and the campaign in one call instead of across three.

    New integrations should not start here.
    """

    @cached_property
    def campaigns(self) -> AsyncCampaignsResource:
        """**Deprecated — use Sender Profiles.**

        The original profile resource, kept because it has live callers. It still works, and its replacement is `/v3/sender-profiles`, which takes the identity and the campaign in one call instead of across three.

        New integrations should not start here.
        """
        return AsyncCampaignsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncProfilesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sentdm/sent-dm-python#accessing-raw-response-data-eg-headers
        """
        return AsyncProfilesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncProfilesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sentdm/sent-dm-python#with_streaming_response
        """
        return AsyncProfilesResourceWithStreamingResponse(self)

    @typing_extensions.deprecated("deprecated")
    async def create(
        self,
        *,
        allow_contact_sharing: Optional[bool] | Omit = omit,
        allow_template_sharing: Optional[bool] | Omit = omit,
        billing_contact: Optional[BillingContactInfoParam] | Omit = omit,
        billing_model: Optional[str] | Omit = omit,
        brand: Optional[BrandsBrandDataParam] | Omit = omit,
        description: Optional[str] | Omit = omit,
        icon: Optional[str] | Omit = omit,
        inherit_contacts: Optional[bool] | Omit = omit,
        inherit_tcr_brand: Optional[bool] | Omit = omit,
        inherit_tcr_campaign: Optional[bool] | Omit = omit,
        inherit_templates: Optional[bool] | Omit = omit,
        name: str | Omit = omit,
        payment_details: Optional[PaymentDetailsParam] | Omit = omit,
        sandbox: bool | Omit = omit,
        short_name: Optional[str] | Omit = omit,
        whatsapp_business_account: Optional[profile_create_params.WhatsappBusinessAccount] | Omit = omit,
        idempotency_key: str | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseOfProfileDetail:
        """
        **Deprecated.** This endpoint is replaced by `/v3/sender-profiles` and will be
        removed in a future release. New integrations should use `/v3/sender-profiles`,
        which models a profile's markets, compliance, brand, campaigns and billing
        explicitly.

        Creates a new sender profile within an organization. Profiles represent
        different brands, departments, or use cases, each with their own messaging
        configuration and settings. Requires admin role in the organization: a signed-in
        admin, or an API key issued with the admin role.

        ## WhatsApp Business Account

        To connect WhatsApp, provide `whatsapp_business_account` with `waba_id` and
        `access_token`. You can also supply `phone_number_id` for an existing number.
        Obtain these from Meta Business Manager by creating a System User with
        `whatsapp_business_messaging` and `whatsapp_business_management` permissions.
        With a number, Sent’s Meta app must be subscribed to the account’s webhooks:
        Sent subscribes it with your `access_token`, which has to be issued for Sent’s
        app. The request fails when the subscription cannot be confirmed.

        Omit the object to create a profile without WhatsApp. The organization’s account
        is never inherited. Only creation with credentials returns a live `waba_id`.
        Profile reads and updates omit it. Sandbox creation can return a placeholder ID.

        ## Brand

        Include the optional `brand` field to create the brand for this profile at the
        same time. Cannot be used when `inherit_tcr_brand` is `true`.

        ## Payment Details

        `billing_model` defaults to `profile`. Explicit `profile` and
        `profile_and_organization` require `billing_contact` for validation. This legacy
        route does not save an invoice recipient or register a card. Omit
        `payment_details` and manage payment methods in the dashboard.

        Args:
          allow_contact_sharing: Deprecated. Accepted and ignored. Contact and template sharing between sender
              profiles is gone — a profile sees only what it owns, and the organization still
              sees all of its profiles' contacts and templates through read-time widening. The
              four columns behind these flags were dropped by M260720120000.

              Bound rather than dropped so the properties survive on the wire and in a
              generated client: an SDK that assigns them keeps compiling, which is the
              compatibility this exists for. Deliberately not refused either — a 400 would
              break an integration that is otherwise working, and the capability they ask for
              is gone either way. Same rule as SendingPhoneNumberProfileId.

              The read is what makes this survivable: every profile reports all four as false,
              so a caller that checks its own write can see it did not take. Requests carrying
              one are logged, so we can tell when nobody sends them any more and the fields
              can go for real.

          billing_contact: Legacy contact validated on explicit profile billing selections at creation and
              on switches to profile billing. Supplying a contact does not update invoice
              delivery.

          billing_model: Omission defaults to profile without requiring billing_contact. Explicit profile
              or profile_and_organization requires billing_contact. Use organization for
              organization billing.

          brand: Brand and KYC data grouped into contact, business, and compliance sections

          description: Profile description (optional)

          icon: HTTP or HTTPS icon URL. On PATCH, an empty string clears it.

          inherit_tcr_brand: Whether this profile inherits TCR brand from organization (default: false)

          inherit_tcr_campaign: Whether this profile inherits TCR campaign from organization (default: false)

          name: Profile name (required)

          payment_details: Deprecated. Omit this field. No card is registered or forwarded to a payment
              processor.

          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          short_name: Profile short name/abbreviation (optional). Must be 3–11 characters, contain
              only letters, numbers, and spaces, and include at least one letter. Example:
              "SALES", "Mkt 2", "Support1".

          whatsapp_business_account: Direct WhatsApp Business Account credentials for a profile. An omitted account
              leaves WhatsApp unconfigured; it is never inherited. Credentials must be
              obtained from Meta Business Manager by creating a System User with
              whatsapp_business_messaging and whatsapp_business_management scopes.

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
            "/v3/profiles",
            body=await async_maybe_transform(
                {
                    "allow_contact_sharing": allow_contact_sharing,
                    "allow_template_sharing": allow_template_sharing,
                    "billing_contact": billing_contact,
                    "billing_model": billing_model,
                    "brand": brand,
                    "description": description,
                    "icon": icon,
                    "inherit_contacts": inherit_contacts,
                    "inherit_tcr_brand": inherit_tcr_brand,
                    "inherit_tcr_campaign": inherit_tcr_campaign,
                    "inherit_templates": inherit_templates,
                    "name": name,
                    "payment_details": payment_details,
                    "sandbox": sandbox,
                    "short_name": short_name,
                    "whatsapp_business_account": whatsapp_business_account,
                },
                profile_create_params.ProfileCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseOfProfileDetail,
        )

    @typing_extensions.deprecated("deprecated")
    async def retrieve(
        self,
        profile_id: str,
        *,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseOfProfileDetail:
        """
        **Deprecated.** This endpoint is replaced by `/v3/sender-profiles` and will be
        removed in a future release. New integrations should use `/v3/sender-profiles`,
        which models a profile's markets, compliance, brand, campaigns and billing
        explicitly.

        Retrieves detailed information about a specific sender profile within an
        organization, including brand and KYC information if a brand has been
        configured.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not profile_id:
            raise ValueError(f"Expected a non-empty value for `profile_id` but received {profile_id!r}")
        extra_headers = {**strip_not_given({"x-profile-id": x_profile_id}), **(extra_headers or {})}
        return await self._get(
            path_template("/v3/profiles/{profile_id}", profile_id=profile_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseOfProfileDetail,
        )

    @typing_extensions.deprecated("deprecated")
    async def update(
        self,
        profile_id: str,
        *,
        allow_contact_sharing: Optional[bool] | Omit = omit,
        allow_number_change_during_onboarding: Optional[bool] | Omit = omit,
        allow_template_sharing: Optional[bool] | Omit = omit,
        billing_contact: Optional[BillingContactInfoParam] | Omit = omit,
        billing_model: Optional[str] | Omit = omit,
        brand: Optional[BrandsBrandDataParam] | Omit = omit,
        description: Optional[str] | Omit = omit,
        icon: Optional[str] | Omit = omit,
        inherit_contacts: Optional[bool] | Omit = omit,
        inherit_tcr_brand: Optional[bool] | Omit = omit,
        inherit_tcr_campaign: Optional[bool] | Omit = omit,
        inherit_templates: Optional[bool] | Omit = omit,
        name: Optional[str] | Omit = omit,
        payment_details: Optional[PaymentDetailsParam] | Omit = omit,
        sandbox: bool | Omit = omit,
        sending_phone_number: Optional[str] | Omit = omit,
        sending_phone_number_profile_id: Optional[str] | Omit = omit,
        sending_whatsapp_number_profile_id: Optional[str] | Omit = omit,
        short_name: Optional[str] | Omit = omit,
        whatsapp_phone_number: Optional[str] | Omit = omit,
        idempotency_key: str | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseOfProfileDetail:
        """
        **Deprecated.** This endpoint is replaced by `/v3/sender-profiles` and will be
        removed in a future release. New integrations should use `/v3/sender-profiles`,
        which models a profile's markets, compliance, brand, campaigns and billing
        explicitly.

        Updates a profile's configuration and settings. Requires admin role in the
        organization: a signed-in admin, or an API key issued with the admin role.
        Supply at least one supported change. An SMS number can be changed on its own.
        Number transfers involve separate operations. If release or association fails,
        other profile edits may already be saved and the old number may have been
        released. Check assignments before retrying. Replace an existing US SMS sender
        with a US number. Without a US sender, a first non-US assignment adds a sender
        in that market and `sending_phone_number` stays null. Check
        `GET /v3/channels/sms` for market senders. A number being released cannot be the
        final sender on the other channel. A WhatsApp-only change cannot release a
        number used by SMS in any market, MMS or voice. Configure WhatsApp on the
        profile before assigning a WhatsApp number. Changing the number clears its old
        Meta phone number ID. The new number needs registration before it can send. An
        empty `sending_phone_number` releases the current US sender when paired with
        another supported edit. Empty input alone returns 400. Whitespace alone is
        ignored. Set `short_name` to `""` to clear it. Omission, null and
        whitespace-only input leave it unchanged.

        ## Brand Management

        Include the optional `brand` field to create or update the brand associated with
        this profile. The brand holds KYC and TCR compliance data (legal business info,
        contact details, messaging vertical). Once a brand has been submitted to TCR it
        cannot be modified. Setting `inherit_tcr_brand: true` and providing `brand` in
        the same request is not allowed.

        ## Payment Details

        Only `billing_model` changes billing. Switching to `profile` or
        `profile_and_organization` requires `billing_contact`. It is validated for
        compatibility but does not change the invoice recipient. A change of payer
        returns `400` while the current payer has a negative balance. Sandbox checks
        billing transitions only for an existing profile you administer in this
        organization, and does not check the payer's balance: a change it accepts can
        still return `400` live. A request with only `billing_contact` returns `400`. Do
        not send `payment_details`: this route does not register a card. Manage payment
        methods in the dashboard.

        ## Deprecated fields

        `sending_phone_number_profile_id` and `sending_whatsapp_number_profile_id` are
        **accepted and ignored**. Sender borrowing is gone: a profile cannot send from
        another profile's number, because two profiles behind one sender makes an
        inbound reply and a delivery receipt ambiguous about whose they are.

        Neither field counts as a change. Sending only retired fields returns `400`.
        Both read back as `null`.

        Give the profile a sender of its own instead — `POST /v3/channels/sms` or
        `POST /v3/channels/whatsapp`, sent with the `x-profile-id` header naming it.

        Args:
          allow_contact_sharing: Deprecated. Accepted and ignored. Contact and template sharing between sender
              profiles is gone — a profile sees only what it owns, and the organization still
              sees all of its profiles' contacts and templates through read-time widening. The
              four columns behind these flags were dropped by M260720120000.

              Retired the same way as SendingPhoneNumberProfileId, and for the same reason:
              the properties stay bound so an SDK that assigns them keeps compiling, and a 400
              would break a working integration over a capability that is gone regardless.
              Every profile reports all four as false, so a caller that checks its own write
              can see it did not take.

          allow_number_change_during_onboarding: Whether number changes are allowed during onboarding (optional)

          billing_contact: Legacy contact validated on explicit profile billing selections at creation and
              on switches to profile billing. Supplying a contact does not update invoice
              delivery.

          billing_model: Billing model: profile, organization, or profile_and_organization (optional).
              Switching to either profile billing model requires billing_contact.

              - "organization": the organization's billing details are used; no profile-level
                billing info needed.
              - "profile": the profile is billed independently.
              - "profile_and_organization": the profile is billed first with the organization
                as fallback.

          brand: Brand and KYC data grouped into contact, business, and compliance sections

          description: Profile description (optional)

          icon: HTTP or HTTPS icon URL. On PATCH, an empty string clears it.

          inherit_tcr_brand: Whether this profile inherits TCR brand from organization (optional)

          inherit_tcr_campaign: Whether this profile inherits TCR campaign from organization (optional)

          name: Profile name (optional)

          payment_details: Deprecated. Omit this field. No card is registered or forwarded to a payment
              processor.

          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          sending_phone_number: Direct phone number for SMS sending (optional). Replace a US sender with another
              US number. With no US sender, a first non-US assignment appears in GET
              /v3/channels/sms and leaves the profile's US sending_phone_number null. An empty
              string alongside another supported edit releases the current US sender. Empty
              input alone returns 400. Omission, null and whitespace leave the number
              unchanged.

          sending_phone_number_profile_id: Deprecated. Accepted and ignored. Sender borrowing is gone: a profile cannot
              send from another profile's SMS number. This field reads back as null. A request
              with only retired fields returns 400.

              Give the profile a sender of its own instead: POST /v3/channels/sms with the
              x-profile-id header naming it.

          short_name: Set to an empty string to clear. Omit or send null to leave unchanged. A new
              name must be 3–11 ASCII letters, digits and spaces, including at least one
              letter. Whitespace alone is ignored.

          whatsapp_phone_number: Direct phone number for WhatsApp sending (optional). An empty string clears it.
              The profile changes after the inventory transfer succeeds. A replacement needs
              its own Meta registration before it can send.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not profile_id:
            raise ValueError(f"Expected a non-empty value for `profile_id` but received {profile_id!r}")
        extra_headers = {
            **strip_not_given(
                {
                    "Idempotency-Key": idempotency_key,
                    "x-profile-id": x_profile_id,
                }
            ),
            **(extra_headers or {}),
        }
        return await self._patch(
            path_template("/v3/profiles/{profile_id}", profile_id=profile_id),
            body=await async_maybe_transform(
                {
                    "allow_contact_sharing": allow_contact_sharing,
                    "allow_number_change_during_onboarding": allow_number_change_during_onboarding,
                    "allow_template_sharing": allow_template_sharing,
                    "billing_contact": billing_contact,
                    "billing_model": billing_model,
                    "brand": brand,
                    "description": description,
                    "icon": icon,
                    "inherit_contacts": inherit_contacts,
                    "inherit_tcr_brand": inherit_tcr_brand,
                    "inherit_tcr_campaign": inherit_tcr_campaign,
                    "inherit_templates": inherit_templates,
                    "name": name,
                    "payment_details": payment_details,
                    "sandbox": sandbox,
                    "sending_phone_number": sending_phone_number,
                    "sending_phone_number_profile_id": sending_phone_number_profile_id,
                    "sending_whatsapp_number_profile_id": sending_whatsapp_number_profile_id,
                    "short_name": short_name,
                    "whatsapp_phone_number": whatsapp_phone_number,
                },
                profile_update_params.ProfileUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseOfProfileDetail,
        )

    @typing_extensions.deprecated("deprecated")
    async def list(
        self,
        *,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseOfProfilesList:
        """
        **Deprecated.** This endpoint is replaced by `/v3/sender-profiles` and will be
        removed in a future release. New integrations should use `/v3/sender-profiles`,
        which models a profile's markets, compliance, brand, campaigns and billing
        explicitly.

        Retrieves all sender profiles within an organization, including brand
        information for each profile. Profiles represent different brands, departments,
        or use cases within an organization, each with their own messaging
        configuration. When authenticated as a specific sender profile, only that
        profile is returned.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"x-profile-id": x_profile_id}), **(extra_headers or {})}
        return await self._get(
            "/v3/profiles",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseOfProfilesList,
        )

    @typing_extensions.deprecated("deprecated")
    async def delete(
        self,
        profile_id: str,
        *,
        sandbox: bool | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        **Deprecated.** This endpoint is replaced by `/v3/sender-profiles` and will be
        removed in a future release. New integrations should use `/v3/sender-profiles`,
        which models a profile's markets, compliance, brand, campaigns and billing
        explicitly.

        Soft deletes a sender profile. The profile will be marked as deleted but data is
        retained. Resource cleanup is best effort. Numbers may remain assigned. WhatsApp
        deregistration is attempted only for the last live account using the number.
        Requires admin role in the organization: a signed-in admin, or an API key issued
        with the admin role.

        A number it holds that your WhatsApp Business Account still carries refuses the
        delete with a `409 CONFLICT_012`, and nothing is deleted: the number would
        return to our shared inventory while Meta still routes WhatsApp to it, and only
        you can take it off the account — deregister **and** delete it in WhatsApp
        Manager, then try again. A `409 CONFLICT_013` means the account could not be
        read, so we cannot tell.

        Args:
          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not profile_id:
            raise ValueError(f"Expected a non-empty value for `profile_id` but received {profile_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        extra_headers = {**strip_not_given({"x-profile-id": x_profile_id}), **(extra_headers or {})}
        return await self._delete(
            path_template("/v3/profiles/{profile_id}", profile_id=profile_id),
            body=await async_maybe_transform({"sandbox": sandbox}, profile_delete_params.ProfileDeleteParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    @typing_extensions.deprecated("deprecated")
    async def complete(
        self,
        profile_id: str,
        *,
        web_hook_url: str,
        sandbox: bool | Omit = omit,
        idempotency_key: str | Omit = omit,
        x_profile_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> APIResponseOfProfileCompletionResult:
        """
        **Deprecated.** This endpoint is replaced by `/v3/sender-profiles` and will be
        removed in a future release. New integrations should use `/v3/sender-profiles`,
        which models a profile's markets, compliance, brand, campaigns and billing
        explicitly.

        Checks setup prerequisites in order. A failure returns 400 at that step; correct
        it and retry to check the remaining steps. An already onboarded profile that
        passes the initial checks returns 200. Otherwise a successful request returns
        202 and starts background provisioning. Sent attempts to report the outcome to
        `webHookUrl`. A 202 does not guarantee activation or callback delivery.

        Requires admin role: a signed-in admin, or an API key issued with the admin
        role. The key can be the organization's or the profile's own, and its account
        must be an admin or owner of the profile, or of the organization it belongs to.
        The key a new profile is issued is a developer key and is refused.

        Live setup checks the following prerequisites. The last check applies only to
        profiles that still need onboarding. Sandbox returns a simulated 202 after
        access checks and skips provisioning.

        - Profile must have a name, short name, and description (short name max 50
          characters, description max 5000)
        - webHookUrl must be supplied on the request
        - A KYC form submission is required
        - A brand is required, either on the profile or inherited from the parent
          organization
        - TCR applications must have at least one campaign, own or inherited
        - Main destinations outside the US must satisfy the applicable document groups
        - TCR applications must state whether they inherit the organization's TCR brand
          and campaign

        Outcome:

        - Successful onboarding sets the profile's public status to `approved`. Check
          the brand, campaigns and channels separately for registration and
          availability.
        - A profile can complete setup without WhatsApp.
        - If the callback does not arrive, read the profile before retrying. A failed
          attempt can leave some setup steps complete.

        Args:
          web_hook_url: Public HTTPS callback. Local and private destinations, numeric host shortcuts
              and restricted ports are rejected.

          sandbox: Set to true to simulate this change. Validation can read live data. Rate limits
              and replay handling still apply.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not profile_id:
            raise ValueError(f"Expected a non-empty value for `profile_id` but received {profile_id!r}")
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
            path_template("/v3/profiles/{profile_id}/complete", profile_id=profile_id),
            body=await async_maybe_transform(
                {
                    "web_hook_url": web_hook_url,
                    "sandbox": sandbox,
                },
                profile_complete_params.ProfileCompleteParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=APIResponseOfProfileCompletionResult,
        )


class ProfilesResourceWithRawResponse:
    def __init__(self, profiles: ProfilesResource) -> None:
        self._profiles = profiles

        self.create = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                profiles.create,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                profiles.retrieve,  # pyright: ignore[reportDeprecated],
            )
        )
        self.update = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                profiles.update,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                profiles.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.delete = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                profiles.delete,  # pyright: ignore[reportDeprecated],
            )
        )
        self.complete = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                profiles.complete,  # pyright: ignore[reportDeprecated],
            )
        )

    @cached_property
    def campaigns(self) -> CampaignsResourceWithRawResponse:
        """**Deprecated — use Sender Profiles.**

        The original profile resource, kept because it has live callers. It still works, and its replacement is `/v3/sender-profiles`, which takes the identity and the campaign in one call instead of across three.

        New integrations should not start here.
        """
        return CampaignsResourceWithRawResponse(self._profiles.campaigns)


class AsyncProfilesResourceWithRawResponse:
    def __init__(self, profiles: AsyncProfilesResource) -> None:
        self._profiles = profiles

        self.create = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                profiles.create,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                profiles.retrieve,  # pyright: ignore[reportDeprecated],
            )
        )
        self.update = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                profiles.update,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                profiles.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.delete = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                profiles.delete,  # pyright: ignore[reportDeprecated],
            )
        )
        self.complete = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                profiles.complete,  # pyright: ignore[reportDeprecated],
            )
        )

    @cached_property
    def campaigns(self) -> AsyncCampaignsResourceWithRawResponse:
        """**Deprecated — use Sender Profiles.**

        The original profile resource, kept because it has live callers. It still works, and its replacement is `/v3/sender-profiles`, which takes the identity and the campaign in one call instead of across three.

        New integrations should not start here.
        """
        return AsyncCampaignsResourceWithRawResponse(self._profiles.campaigns)


class ProfilesResourceWithStreamingResponse:
    def __init__(self, profiles: ProfilesResource) -> None:
        self._profiles = profiles

        self.create = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                profiles.create,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                profiles.retrieve,  # pyright: ignore[reportDeprecated],
            )
        )
        self.update = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                profiles.update,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                profiles.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.delete = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                profiles.delete,  # pyright: ignore[reportDeprecated],
            )
        )
        self.complete = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                profiles.complete,  # pyright: ignore[reportDeprecated],
            )
        )

    @cached_property
    def campaigns(self) -> CampaignsResourceWithStreamingResponse:
        """**Deprecated — use Sender Profiles.**

        The original profile resource, kept because it has live callers. It still works, and its replacement is `/v3/sender-profiles`, which takes the identity and the campaign in one call instead of across three.

        New integrations should not start here.
        """
        return CampaignsResourceWithStreamingResponse(self._profiles.campaigns)


class AsyncProfilesResourceWithStreamingResponse:
    def __init__(self, profiles: AsyncProfilesResource) -> None:
        self._profiles = profiles

        self.create = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                profiles.create,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                profiles.retrieve,  # pyright: ignore[reportDeprecated],
            )
        )
        self.update = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                profiles.update,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                profiles.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.delete = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                profiles.delete,  # pyright: ignore[reportDeprecated],
            )
        )
        self.complete = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                profiles.complete,  # pyright: ignore[reportDeprecated],
            )
        )

    @cached_property
    def campaigns(self) -> AsyncCampaignsResourceWithStreamingResponse:
        """**Deprecated — use Sender Profiles.**

        The original profile resource, kept because it has live callers. It still works, and its replacement is `/v3/sender-profiles`, which takes the identity and the campaign in one call instead of across three.

        New integrations should not start here.
        """
        return AsyncCampaignsResourceWithStreamingResponse(self._profiles.campaigns)
