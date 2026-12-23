# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from sent_dm import Sent, AsyncSent

from sent_dm.types.channels import APIResponseOfWhatsappChannel

from typing import cast, Any

import os
import pytest
import httpx
from typing_extensions import get_args
from respx import MockRouter
from sent_dm import Sent, AsyncSent
from tests.utils import assert_matches_type
from sent_dm.types.channels import whatsapp_create_params

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")

class TestWhatsapp:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=['loose', 'strict'])


    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Sent) -> None:
        whatsapp = client.channels.whatsapp.create()
        assert_matches_type(APIResponseOfWhatsappChannel, whatsapp, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Sent) -> None:
        whatsapp = client.channels.whatsapp.create(
            phone_number_id="106540352242922",
            sandbox=False,
            waba_id="102290129340398",
            idempotency_key="req_abc123_retry1",
            x_profile_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(APIResponseOfWhatsappChannel, whatsapp, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Sent) -> None:

        response = client.channels.whatsapp.with_raw_response.create()

        assert response.is_closed is True
        assert response.http_request.headers.get('X-Stainless-Lang') == 'python'
        whatsapp = response.parse()
        assert_matches_type(APIResponseOfWhatsappChannel, whatsapp, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Sent) -> None:
        with client.channels.whatsapp.with_streaming_response.create() as response :
            assert not response.is_closed
            assert response.http_request.headers.get('X-Stainless-Lang') == 'python'

            whatsapp = response.parse()
            assert_matches_type(APIResponseOfWhatsappChannel, whatsapp, path=['response'])

        assert cast(Any, response.is_closed) is True
class TestAsyncWhatsapp:
    parametrize = pytest.mark.parametrize("async_client", [False, True, {'http_client': 'aiohttp'}], indirect=True, ids=['loose', 'strict', 'aiohttp'])


    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncSent) -> None:
        whatsapp = await async_client.channels.whatsapp.create()
        assert_matches_type(APIResponseOfWhatsappChannel, whatsapp, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncSent) -> None:
        whatsapp = await async_client.channels.whatsapp.create(
            phone_number_id="106540352242922",
            sandbox=False,
            waba_id="102290129340398",
            idempotency_key="req_abc123_retry1",
            x_profile_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(APIResponseOfWhatsappChannel, whatsapp, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncSent) -> None:

        response = await async_client.channels.whatsapp.with_raw_response.create()

        assert response.is_closed is True
        assert response.http_request.headers.get('X-Stainless-Lang') == 'python'
        whatsapp = await response.parse()
        assert_matches_type(APIResponseOfWhatsappChannel, whatsapp, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncSent) -> None:
        async with async_client.channels.whatsapp.with_streaming_response.create() as response :
            assert not response.is_closed
            assert response.http_request.headers.get('X-Stainless-Lang') == 'python'

            whatsapp = await response.parse()
            assert_matches_type(APIResponseOfWhatsappChannel, whatsapp, path=['response'])

        assert cast(Any, response.is_closed) is True