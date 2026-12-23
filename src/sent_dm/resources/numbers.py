# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from .._resource import SyncAPIResource, AsyncAPIResource

from .._compat import cached_property

from .._utils import path_template, strip_not_given, is_given

from ..types.api_response_of_number_lookup_result import APIResponseOfNumberLookupResult

from .._base_client import make_request_options

from .._types import Omit, omit, NotGiven

from .._response import to_raw_response_wrapper, async_to_raw_response_wrapper, to_streamed_response_wrapper, async_to_streamed_response_wrapper

from typing_extensions import Literal, overload
from .._types import Timeout, Headers, NotGiven, not_given, Omit, omit, NoneType, Query, Body

__all__ = ["NumbersResource", "AsyncNumbersResource"]

class NumbersResource(SyncAPIResource):
    """What a phone number actually is, before you send to it.

    A lookup returns the number's country, line type and carrier, which is what decides whether it is reachable on a channel and what it costs. Worth doing on import rather than on send: a landline in a contact list is a message that can never be delivered.
    """
    @cached_property
    def with_raw_response(self) -> NumbersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sentdm/sent-dm-python#accessing-raw-response-data-eg-headers
        """
        return NumbersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> NumbersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sentdm/sent-dm-python#with_streaming_response
        """
        return NumbersResourceWithStreamingResponse(self)

    def lookup(self,
    phone_number: str,
    *,
    x_profile_id: str | Omit = omit,
    # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
    # The extra values given here take precedence over values defined on the client or passed to this method.
    extra_headers: Headers | None = None,
    extra_query: Query | None = None,
    extra_body: Body | None = None,
    timeout: float | httpx.Timeout | None | NotGiven = not_given,) -> APIResponseOfNumberLookupResult:
        """Looks up a normalized phone number.

        Available fields depend on the provider: a
        carrier name can be available without line type, porting or VoIP data. The
        internal fallback can create an index contact and seed channel records for a new
        number, returning 200 with number, validity, line type and country code when
        available.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not phone_number:
          raise ValueError(
            f'Expected a non-empty value for `phone_number` but received {phone_number!r}'
          )
        extra_headers = { **strip_not_given({
            "x-profile-id": x_profile_id
        }), **(extra_headers or {}) }
        return self._get(
            path_template("/v3/numbers/lookup/{phone_number}", phone_number=phone_number),
            options=make_request_options(extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout),
            cast_to=APIResponseOfNumberLookupResult,
        )

class AsyncNumbersResource(AsyncAPIResource):
    """What a phone number actually is, before you send to it.

    A lookup returns the number's country, line type and carrier, which is what decides whether it is reachable on a channel and what it costs. Worth doing on import rather than on send: a landline in a contact list is a message that can never be delivered.
    """
    @cached_property
    def with_raw_response(self) -> AsyncNumbersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/sentdm/sent-dm-python#accessing-raw-response-data-eg-headers
        """
        return AsyncNumbersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncNumbersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/sentdm/sent-dm-python#with_streaming_response
        """
        return AsyncNumbersResourceWithStreamingResponse(self)

    async def lookup(self,
    phone_number: str,
    *,
    x_profile_id: str | Omit = omit,
    # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
    # The extra values given here take precedence over values defined on the client or passed to this method.
    extra_headers: Headers | None = None,
    extra_query: Query | None = None,
    extra_body: Body | None = None,
    timeout: float | httpx.Timeout | None | NotGiven = not_given,) -> APIResponseOfNumberLookupResult:
        """Looks up a normalized phone number.

        Available fields depend on the provider: a
        carrier name can be available without line type, porting or VoIP data. The
        internal fallback can create an index contact and seed channel records for a new
        number, returning 200 with number, validity, line type and country code when
        available.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not phone_number:
          raise ValueError(
            f'Expected a non-empty value for `phone_number` but received {phone_number!r}'
          )
        extra_headers = { **strip_not_given({
            "x-profile-id": x_profile_id
        }), **(extra_headers or {}) }
        return await self._get(
            path_template("/v3/numbers/lookup/{phone_number}", phone_number=phone_number),
            options=make_request_options(extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout),
            cast_to=APIResponseOfNumberLookupResult,
        )

class NumbersResourceWithRawResponse:
    def __init__(self, numbers: NumbersResource) -> None:
        self._numbers = numbers

        self.lookup = to_raw_response_wrapper(
            numbers.lookup,
        )

class AsyncNumbersResourceWithRawResponse:
    def __init__(self, numbers: AsyncNumbersResource) -> None:
        self._numbers = numbers

        self.lookup = async_to_raw_response_wrapper(
            numbers.lookup,
        )

class NumbersResourceWithStreamingResponse:
    def __init__(self, numbers: NumbersResource) -> None:
        self._numbers = numbers

        self.lookup = to_streamed_response_wrapper(
            numbers.lookup,
        )

class AsyncNumbersResourceWithStreamingResponse:
    def __init__(self, numbers: AsyncNumbersResource) -> None:
        self._numbers = numbers

        self.lookup = async_to_streamed_response_wrapper(
            numbers.lookup,
        )