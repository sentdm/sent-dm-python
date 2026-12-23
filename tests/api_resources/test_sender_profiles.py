# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from sent_dm import Sent, AsyncSent

from sent_dm.types import APIResponseOfSenderProfile, SenderProfile

from typing import cast, Any

from sent_dm.pagination import SyncSenderProfilesPage, AsyncSenderProfilesPage

import os
import pytest
import httpx
from typing_extensions import get_args
from respx import MockRouter
from sent_dm import Sent, AsyncSent
from tests.utils import assert_matches_type
from sent_dm.types import sender_profile_create_params
from sent_dm.types import sender_profile_update_params
from sent_dm.types import sender_profile_list_params
from sent_dm.types import sender_profile_delete_params
from sent_dm.types.channels import MarketCompliance

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")

class TestSenderProfiles:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=['loose', 'strict'])


    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Sent) -> None:
        sender_profile = client.sender_profiles.create()
        assert_matches_type(APIResponseOfSenderProfile, sender_profile, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Sent) -> None:
        sender_profile = client.sender_profiles.create(
            agent_template_id=None,
            billing=None,
            channels={
                "rcs": {},
                "sms": {
                    "country": "US",
                    "number_type": "TEN_DLC",
                    "area_codes": ["string"],
                    "numbers": [{
                        "area_code": "area_code",
                        "quantity": 1,
                    }],
                    "sender_value": "sender_value",
                },
                "whatsapp": {
                    "waba_id": "P",
                    "phone_number_id": "x",
                },
            },
            compliance={
                "brand": {
                    "business_name": "xxx",
                    "city": "city",
                    "contact_email": "dev@stainless.com",
                    "contact_name": "contact_name",
                    "contact_phone": "contact_phone",
                    "country": "country",
                    "ein_issuing_country": "ein_issuing_country",
                    "entity_type": "PRIVATE_PROFIT",
                    "inherit": True,
                    "legal_name": "legal_name",
                    "postal_code": "postal_code",
                    "state": "state",
                    "street": "street",
                    "tax_id": "xx",
                    "tax_id_type": "tax_id_type",
                    "website": "website",
                },
                "campaign": {
                    "description": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                    "help_keywords": "help_keywords",
                    "help_message": "xxxxxxxxxxxxxxxxxxxx",
                    "inherit": True,
                    "message_flow": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                    "opt_in_keywords": "opt_in_keywords",
                    "opt_in_message": "xxxxxxxxxxxxxxxxxxxx",
                    "opt_out_keywords": "opt_out_keywords",
                    "opt_out_message": "xxxxxxxxxxxxxxxxxxxx",
                    "privacy_policy_link": "privacy_policy_link",
                    "terms_and_conditions_link": "terms_and_conditions_link",
                    "use_cases": [{
                        "sample_messages": ["xxxxxxxxxxxxxxxxxxxx"],
                        "use_case": "MARKETING",
                    }],
                    "volume": "volume",
                },
            },
            description=None,
            name="Example Retail",
            notifications=None,
            sandbox=False,
            short_name="Example",
            idempotency_key="req_abc123_retry1",
        )
        assert_matches_type(APIResponseOfSenderProfile, sender_profile, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Sent) -> None:

        response = client.sender_profiles.with_raw_response.create()

        assert response.is_closed is True
        assert response.http_request.headers.get('X-Stainless-Lang') == 'python'
        sender_profile = response.parse()
        assert_matches_type(APIResponseOfSenderProfile, sender_profile, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Sent) -> None:
        with client.sender_profiles.with_streaming_response.create() as response :
            assert not response.is_closed
            assert response.http_request.headers.get('X-Stainless-Lang') == 'python'

            sender_profile = response.parse()
            assert_matches_type(APIResponseOfSenderProfile, sender_profile, path=['response'])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Sent) -> None:
        sender_profile = client.sender_profiles.retrieve(
            "770e8400-e29b-41d4-a716-446655440002",
        )
        assert_matches_type(APIResponseOfSenderProfile, sender_profile, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Sent) -> None:

        response = client.sender_profiles.with_raw_response.retrieve(
            "770e8400-e29b-41d4-a716-446655440002",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get('X-Stainless-Lang') == 'python'
        sender_profile = response.parse()
        assert_matches_type(APIResponseOfSenderProfile, sender_profile, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Sent) -> None:
        with client.sender_profiles.with_streaming_response.retrieve(
            "770e8400-e29b-41d4-a716-446655440002",
        ) as response :
            assert not response.is_closed
            assert response.http_request.headers.get('X-Stainless-Lang') == 'python'

            sender_profile = response.parse()
            assert_matches_type(APIResponseOfSenderProfile, sender_profile, path=['response'])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Sent) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
          client.sender_profiles.with_raw_response.retrieve(
              "",
          )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Sent) -> None:
        sender_profile = client.sender_profiles.update(
            id="770e8400-e29b-41d4-a716-446655440002",
            body={
                "name": "Example Retail Renamed",
                "short_name": "EXMPL",
                "notifications": "ORGANIZATION",
                "sandbox": False,
            },
        )
        assert_matches_type(APIResponseOfSenderProfile, sender_profile, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Sent) -> None:
        sender_profile = client.sender_profiles.update(
            id="770e8400-e29b-41d4-a716-446655440002",
            body={
                "sandbox": False,
                "name": "Example Retail Renamed",
                "short_name": "EXMPL",
                "notifications": "ORGANIZATION",
                "description": None,
            },
            idempotency_key="req_abc123_retry1",
        )
        assert_matches_type(APIResponseOfSenderProfile, sender_profile, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Sent) -> None:

        response = client.sender_profiles.with_raw_response.update(
            id="770e8400-e29b-41d4-a716-446655440002",
            body={
                "name": "Example Retail Renamed",
                "short_name": "EXMPL",
                "notifications": "ORGANIZATION",
                "sandbox": False,
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get('X-Stainless-Lang') == 'python'
        sender_profile = response.parse()
        assert_matches_type(APIResponseOfSenderProfile, sender_profile, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Sent) -> None:
        with client.sender_profiles.with_streaming_response.update(
            id="770e8400-e29b-41d4-a716-446655440002",
            body={
                "name": "Example Retail Renamed",
                "short_name": "EXMPL",
                "notifications": "ORGANIZATION",
                "sandbox": False,
            },
        ) as response :
            assert not response.is_closed
            assert response.http_request.headers.get('X-Stainless-Lang') == 'python'

            sender_profile = response.parse()
            assert_matches_type(APIResponseOfSenderProfile, sender_profile, path=['response'])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Sent) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
          client.sender_profiles.with_raw_response.update(
              id="",
              body={
                  "name": "Example Retail Renamed",
                  "short_name": "EXMPL",
                  "notifications": "ORGANIZATION",
                  "sandbox": False,
              },
          )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Sent) -> None:
        sender_profile = client.sender_profiles.list()
        assert_matches_type(SyncSenderProfilesPage[SenderProfile], sender_profile, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Sent) -> None:
        sender_profile = client.sender_profiles.list(
            page=1,
            page_size=1,
        )
        assert_matches_type(SyncSenderProfilesPage[SenderProfile], sender_profile, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Sent) -> None:

        response = client.sender_profiles.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get('X-Stainless-Lang') == 'python'
        sender_profile = response.parse()
        assert_matches_type(SyncSenderProfilesPage[SenderProfile], sender_profile, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Sent) -> None:
        with client.sender_profiles.with_streaming_response.list() as response :
            assert not response.is_closed
            assert response.http_request.headers.get('X-Stainless-Lang') == 'python'

            sender_profile = response.parse()
            assert_matches_type(SyncSenderProfilesPage[SenderProfile], sender_profile, path=['response'])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Sent) -> None:
        sender_profile = client.sender_profiles.delete(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert sender_profile is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete_with_all_params(self, client: Sent) -> None:
        sender_profile = client.sender_profiles.delete(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            sandbox=False,
        )
        assert sender_profile is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Sent) -> None:

        response = client.sender_profiles.with_raw_response.delete(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get('X-Stainless-Lang') == 'python'
        sender_profile = response.parse()
        assert sender_profile is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Sent) -> None:
        with client.sender_profiles.with_streaming_response.delete(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response :
            assert not response.is_closed
            assert response.http_request.headers.get('X-Stainless-Lang') == 'python'

            sender_profile = response.parse()
            assert sender_profile is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Sent) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
          client.sender_profiles.with_raw_response.delete(
              id="",
          )
class TestAsyncSenderProfiles:
    parametrize = pytest.mark.parametrize("async_client", [False, True, {'http_client': 'aiohttp'}], indirect=True, ids=['loose', 'strict', 'aiohttp'])


    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncSent) -> None:
        sender_profile = await async_client.sender_profiles.create()
        assert_matches_type(APIResponseOfSenderProfile, sender_profile, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncSent) -> None:
        sender_profile = await async_client.sender_profiles.create(
            agent_template_id=None,
            billing=None,
            channels={
                "rcs": {},
                "sms": {
                    "country": "US",
                    "number_type": "TEN_DLC",
                    "area_codes": ["string"],
                    "numbers": [{
                        "area_code": "area_code",
                        "quantity": 1,
                    }],
                    "sender_value": "sender_value",
                },
                "whatsapp": {
                    "waba_id": "P",
                    "phone_number_id": "x",
                },
            },
            compliance={
                "brand": {
                    "business_name": "xxx",
                    "city": "city",
                    "contact_email": "dev@stainless.com",
                    "contact_name": "contact_name",
                    "contact_phone": "contact_phone",
                    "country": "country",
                    "ein_issuing_country": "ein_issuing_country",
                    "entity_type": "PRIVATE_PROFIT",
                    "inherit": True,
                    "legal_name": "legal_name",
                    "postal_code": "postal_code",
                    "state": "state",
                    "street": "street",
                    "tax_id": "xx",
                    "tax_id_type": "tax_id_type",
                    "website": "website",
                },
                "campaign": {
                    "description": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                    "help_keywords": "help_keywords",
                    "help_message": "xxxxxxxxxxxxxxxxxxxx",
                    "inherit": True,
                    "message_flow": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
                    "opt_in_keywords": "opt_in_keywords",
                    "opt_in_message": "xxxxxxxxxxxxxxxxxxxx",
                    "opt_out_keywords": "opt_out_keywords",
                    "opt_out_message": "xxxxxxxxxxxxxxxxxxxx",
                    "privacy_policy_link": "privacy_policy_link",
                    "terms_and_conditions_link": "terms_and_conditions_link",
                    "use_cases": [{
                        "sample_messages": ["xxxxxxxxxxxxxxxxxxxx"],
                        "use_case": "MARKETING",
                    }],
                    "volume": "volume",
                },
            },
            description=None,
            name="Example Retail",
            notifications=None,
            sandbox=False,
            short_name="Example",
            idempotency_key="req_abc123_retry1",
        )
        assert_matches_type(APIResponseOfSenderProfile, sender_profile, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncSent) -> None:

        response = await async_client.sender_profiles.with_raw_response.create()

        assert response.is_closed is True
        assert response.http_request.headers.get('X-Stainless-Lang') == 'python'
        sender_profile = await response.parse()
        assert_matches_type(APIResponseOfSenderProfile, sender_profile, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncSent) -> None:
        async with async_client.sender_profiles.with_streaming_response.create() as response :
            assert not response.is_closed
            assert response.http_request.headers.get('X-Stainless-Lang') == 'python'

            sender_profile = await response.parse()
            assert_matches_type(APIResponseOfSenderProfile, sender_profile, path=['response'])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncSent) -> None:
        sender_profile = await async_client.sender_profiles.retrieve(
            "770e8400-e29b-41d4-a716-446655440002",
        )
        assert_matches_type(APIResponseOfSenderProfile, sender_profile, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncSent) -> None:

        response = await async_client.sender_profiles.with_raw_response.retrieve(
            "770e8400-e29b-41d4-a716-446655440002",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get('X-Stainless-Lang') == 'python'
        sender_profile = await response.parse()
        assert_matches_type(APIResponseOfSenderProfile, sender_profile, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncSent) -> None:
        async with async_client.sender_profiles.with_streaming_response.retrieve(
            "770e8400-e29b-41d4-a716-446655440002",
        ) as response :
            assert not response.is_closed
            assert response.http_request.headers.get('X-Stainless-Lang') == 'python'

            sender_profile = await response.parse()
            assert_matches_type(APIResponseOfSenderProfile, sender_profile, path=['response'])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncSent) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
          await async_client.sender_profiles.with_raw_response.retrieve(
              "",
          )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncSent) -> None:
        sender_profile = await async_client.sender_profiles.update(
            id="770e8400-e29b-41d4-a716-446655440002",
            body={
                "name": "Example Retail Renamed",
                "short_name": "EXMPL",
                "notifications": "ORGANIZATION",
                "sandbox": False,
            },
        )
        assert_matches_type(APIResponseOfSenderProfile, sender_profile, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncSent) -> None:
        sender_profile = await async_client.sender_profiles.update(
            id="770e8400-e29b-41d4-a716-446655440002",
            body={
                "sandbox": False,
                "name": "Example Retail Renamed",
                "short_name": "EXMPL",
                "notifications": "ORGANIZATION",
                "description": None,
            },
            idempotency_key="req_abc123_retry1",
        )
        assert_matches_type(APIResponseOfSenderProfile, sender_profile, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncSent) -> None:

        response = await async_client.sender_profiles.with_raw_response.update(
            id="770e8400-e29b-41d4-a716-446655440002",
            body={
                "name": "Example Retail Renamed",
                "short_name": "EXMPL",
                "notifications": "ORGANIZATION",
                "sandbox": False,
            },
        )

        assert response.is_closed is True
        assert response.http_request.headers.get('X-Stainless-Lang') == 'python'
        sender_profile = await response.parse()
        assert_matches_type(APIResponseOfSenderProfile, sender_profile, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncSent) -> None:
        async with async_client.sender_profiles.with_streaming_response.update(
            id="770e8400-e29b-41d4-a716-446655440002",
            body={
                "name": "Example Retail Renamed",
                "short_name": "EXMPL",
                "notifications": "ORGANIZATION",
                "sandbox": False,
            },
        ) as response :
            assert not response.is_closed
            assert response.http_request.headers.get('X-Stainless-Lang') == 'python'

            sender_profile = await response.parse()
            assert_matches_type(APIResponseOfSenderProfile, sender_profile, path=['response'])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncSent) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
          await async_client.sender_profiles.with_raw_response.update(
              id="",
              body={
                  "name": "Example Retail Renamed",
                  "short_name": "EXMPL",
                  "notifications": "ORGANIZATION",
                  "sandbox": False,
              },
          )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncSent) -> None:
        sender_profile = await async_client.sender_profiles.list()
        assert_matches_type(AsyncSenderProfilesPage[SenderProfile], sender_profile, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncSent) -> None:
        sender_profile = await async_client.sender_profiles.list(
            page=1,
            page_size=1,
        )
        assert_matches_type(AsyncSenderProfilesPage[SenderProfile], sender_profile, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncSent) -> None:

        response = await async_client.sender_profiles.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get('X-Stainless-Lang') == 'python'
        sender_profile = await response.parse()
        assert_matches_type(AsyncSenderProfilesPage[SenderProfile], sender_profile, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncSent) -> None:
        async with async_client.sender_profiles.with_streaming_response.list() as response :
            assert not response.is_closed
            assert response.http_request.headers.get('X-Stainless-Lang') == 'python'

            sender_profile = await response.parse()
            assert_matches_type(AsyncSenderProfilesPage[SenderProfile], sender_profile, path=['response'])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncSent) -> None:
        sender_profile = await async_client.sender_profiles.delete(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert sender_profile is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete_with_all_params(self, async_client: AsyncSent) -> None:
        sender_profile = await async_client.sender_profiles.delete(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            sandbox=False,
        )
        assert sender_profile is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncSent) -> None:

        response = await async_client.sender_profiles.with_raw_response.delete(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get('X-Stainless-Lang') == 'python'
        sender_profile = await response.parse()
        assert sender_profile is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncSent) -> None:
        async with async_client.sender_profiles.with_streaming_response.delete(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response :
            assert not response.is_closed
            assert response.http_request.headers.get('X-Stainless-Lang') == 'python'

            sender_profile = await response.parse()
            assert sender_profile is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncSent) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
          await async_client.sender_profiles.with_raw_response.delete(
              id="",
          )