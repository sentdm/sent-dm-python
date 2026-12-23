# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from sent_dm import Sent, AsyncSent

from sent_dm.types import APIResponseTemplate, Template

from typing import cast, Any

from sent_dm.pagination import SyncTemplatesPage, AsyncTemplatesPage

import os
import pytest
import httpx
from typing_extensions import get_args
from respx import MockRouter
from sent_dm import Sent, AsyncSent
from tests.utils import assert_matches_type
from sent_dm.types import template_create_params
from sent_dm.types import template_update_params
from sent_dm.types import template_list_params
from sent_dm.types import template_delete_params
from sent_dm.types import TemplateDefinition

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")

class TestTemplates:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=['loose', 'strict'])


    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Sent) -> None:
        template = client.templates.create()
        assert_matches_type(APIResponseTemplate, template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Sent) -> None:
        template = client.templates.create(
            auto_create_for_sp=False,
            category="MARKETING",
            creation_source=None,
            definition={
                "body": {
                    "mms": {
                        "template": "P"
                    },
                    "multi_channel": {
                        "template": "Hello {{0:variable}}! Welcome to {{1:variable}}. We are glad to have you on board.",
                        "type": "text",
                        "variables": [{
                            "props": {
                                "variableType": "text",
                                "sample": "John",
                            },
                            "type": "variable",
                            "id": 0,
                            "name": "name",
                        }, {
                            "props": {
                                "variableType": "text",
                                "sample": "SentDM",
                            },
                            "type": "variable",
                            "id": 1,
                            "name": "company",
                        }],
                    },
                    "rcs": {
                        "template": "x",
                        "type": "type",
                        "variables": [{
                            "props": {},
                            "type": "variable",
                            "id": 0,
                            "name": "x",
                        }],
                    },
                    "sms": {
                        "template": "x",
                        "type": "type",
                        "variables": [{
                            "props": {},
                            "type": "variable",
                            "id": 0,
                            "name": "x",
                        }],
                    },
                    "whatsapp": {
                        "template": "x",
                        "type": "type",
                        "variables": [{
                            "props": {},
                            "type": "variable",
                            "id": 0,
                            "name": "x",
                        }],
                    },
                },
                "authentication_config": {
                    "add_security_recommendation": True,
                    "code_expiration_minutes": 0,
                },
                "buttons": [{
                    "props": {},
                    "type": "QUICK_REPLY",
                    "id": 0,
                }],
                "definition_version": "1.0",
                "footer": {
                    "template": "P",
                    "type": "type",
                    "variables": [{
                        "props": {},
                        "type": "variable",
                        "id": 0,
                        "name": "x",
                    }],
                },
                "header": {
                    "example_url": "https://example.com",
                    "location": {
                        "address": "x",
                        "latitude": "x",
                        "longitude": "x",
                        "name": "x",
                    },
                    "static_resource": True,
                    "template": "template",
                    "type": "type",
                    "variables": [{
                        "props": {},
                        "type": "variable",
                        "id": 0,
                        "name": "x",
                    }],
                },
            },
            language="en_US",
            name="Welcome Message",
            sandbox=False,
            submit_for_review=False,
            idempotency_key="req_abc123_retry1",
            x_profile_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(APIResponseTemplate, template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Sent) -> None:

        response = client.templates.with_raw_response.create()

        assert response.is_closed is True
        assert response.http_request.headers.get('X-Stainless-Lang') == 'python'
        template = response.parse()
        assert_matches_type(APIResponseTemplate, template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Sent) -> None:
        with client.templates.with_streaming_response.create() as response :
            assert not response.is_closed
            assert response.http_request.headers.get('X-Stainless-Lang') == 'python'

            template = response.parse()
            assert_matches_type(APIResponseTemplate, template, path=['response'])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Sent) -> None:
        template = client.templates.retrieve(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
        )
        assert_matches_type(APIResponseTemplate, template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_with_all_params(self, client: Sent) -> None:
        template = client.templates.retrieve(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
            x_profile_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(APIResponseTemplate, template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Sent) -> None:

        response = client.templates.with_raw_response.retrieve(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get('X-Stainless-Lang') == 'python'
        template = response.parse()
        assert_matches_type(APIResponseTemplate, template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Sent) -> None:
        with client.templates.with_streaming_response.retrieve(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
        ) as response :
            assert not response.is_closed
            assert response.http_request.headers.get('X-Stainless-Lang') == 'python'

            template = response.parse()
            assert_matches_type(APIResponseTemplate, template, path=['response'])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Sent) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
          client.templates.with_raw_response.retrieve(
              id="",
          )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Sent) -> None:
        template = client.templates.update(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
        )
        assert_matches_type(APIResponseTemplate, template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Sent) -> None:
        template = client.templates.update(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
            category="MARKETING",
            definition=None,
            language=None,
            name="Updated Welcome Message",
            sandbox=False,
            submit_for_review=False,
            idempotency_key="req_abc123_retry1",
            x_profile_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(APIResponseTemplate, template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Sent) -> None:

        response = client.templates.with_raw_response.update(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get('X-Stainless-Lang') == 'python'
        template = response.parse()
        assert_matches_type(APIResponseTemplate, template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Sent) -> None:
        with client.templates.with_streaming_response.update(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
        ) as response :
            assert not response.is_closed
            assert response.http_request.headers.get('X-Stainless-Lang') == 'python'

            template = response.parse()
            assert_matches_type(APIResponseTemplate, template, path=['response'])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Sent) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
          client.templates.with_raw_response.update(
              id="",
          )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Sent) -> None:
        template = client.templates.list()
        assert_matches_type(SyncTemplatesPage[Template], template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Sent) -> None:
        template = client.templates.list(
            category="category",
            is_welcome_playground=True,
            page=1,
            page_size=1,
            search="search",
            status="status",
            x_profile_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(SyncTemplatesPage[Template], template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Sent) -> None:

        response = client.templates.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get('X-Stainless-Lang') == 'python'
        template = response.parse()
        assert_matches_type(SyncTemplatesPage[Template], template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Sent) -> None:
        with client.templates.with_streaming_response.list() as response :
            assert not response.is_closed
            assert response.http_request.headers.get('X-Stainless-Lang') == 'python'

            template = response.parse()
            assert_matches_type(SyncTemplatesPage[Template], template, path=['response'])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Sent) -> None:
        template = client.templates.delete(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
        )
        assert template is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete_with_all_params(self, client: Sent) -> None:
        template = client.templates.delete(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
            delete_from_meta=False,
            sandbox=False,
            x_profile_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert template is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Sent) -> None:

        response = client.templates.with_raw_response.delete(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get('X-Stainless-Lang') == 'python'
        template = response.parse()
        assert template is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Sent) -> None:
        with client.templates.with_streaming_response.delete(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
        ) as response :
            assert not response.is_closed
            assert response.http_request.headers.get('X-Stainless-Lang') == 'python'

            template = response.parse()
            assert template is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Sent) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
          client.templates.with_raw_response.delete(
              id="",
          )
class TestAsyncTemplates:
    parametrize = pytest.mark.parametrize("async_client", [False, True, {'http_client': 'aiohttp'}], indirect=True, ids=['loose', 'strict', 'aiohttp'])


    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncSent) -> None:
        template = await async_client.templates.create()
        assert_matches_type(APIResponseTemplate, template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncSent) -> None:
        template = await async_client.templates.create(
            auto_create_for_sp=False,
            category="MARKETING",
            creation_source=None,
            definition={
                "body": {
                    "mms": {
                        "template": "P"
                    },
                    "multi_channel": {
                        "template": "Hello {{0:variable}}! Welcome to {{1:variable}}. We are glad to have you on board.",
                        "type": "text",
                        "variables": [{
                            "props": {
                                "variableType": "text",
                                "sample": "John",
                            },
                            "type": "variable",
                            "id": 0,
                            "name": "name",
                        }, {
                            "props": {
                                "variableType": "text",
                                "sample": "SentDM",
                            },
                            "type": "variable",
                            "id": 1,
                            "name": "company",
                        }],
                    },
                    "rcs": {
                        "template": "x",
                        "type": "type",
                        "variables": [{
                            "props": {},
                            "type": "variable",
                            "id": 0,
                            "name": "x",
                        }],
                    },
                    "sms": {
                        "template": "x",
                        "type": "type",
                        "variables": [{
                            "props": {},
                            "type": "variable",
                            "id": 0,
                            "name": "x",
                        }],
                    },
                    "whatsapp": {
                        "template": "x",
                        "type": "type",
                        "variables": [{
                            "props": {},
                            "type": "variable",
                            "id": 0,
                            "name": "x",
                        }],
                    },
                },
                "authentication_config": {
                    "add_security_recommendation": True,
                    "code_expiration_minutes": 0,
                },
                "buttons": [{
                    "props": {},
                    "type": "QUICK_REPLY",
                    "id": 0,
                }],
                "definition_version": "1.0",
                "footer": {
                    "template": "P",
                    "type": "type",
                    "variables": [{
                        "props": {},
                        "type": "variable",
                        "id": 0,
                        "name": "x",
                    }],
                },
                "header": {
                    "example_url": "https://example.com",
                    "location": {
                        "address": "x",
                        "latitude": "x",
                        "longitude": "x",
                        "name": "x",
                    },
                    "static_resource": True,
                    "template": "template",
                    "type": "type",
                    "variables": [{
                        "props": {},
                        "type": "variable",
                        "id": 0,
                        "name": "x",
                    }],
                },
            },
            language="en_US",
            name="Welcome Message",
            sandbox=False,
            submit_for_review=False,
            idempotency_key="req_abc123_retry1",
            x_profile_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(APIResponseTemplate, template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncSent) -> None:

        response = await async_client.templates.with_raw_response.create()

        assert response.is_closed is True
        assert response.http_request.headers.get('X-Stainless-Lang') == 'python'
        template = await response.parse()
        assert_matches_type(APIResponseTemplate, template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncSent) -> None:
        async with async_client.templates.with_streaming_response.create() as response :
            assert not response.is_closed
            assert response.http_request.headers.get('X-Stainless-Lang') == 'python'

            template = await response.parse()
            assert_matches_type(APIResponseTemplate, template, path=['response'])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncSent) -> None:
        template = await async_client.templates.retrieve(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
        )
        assert_matches_type(APIResponseTemplate, template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncSent) -> None:
        template = await async_client.templates.retrieve(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
            x_profile_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(APIResponseTemplate, template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncSent) -> None:

        response = await async_client.templates.with_raw_response.retrieve(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get('X-Stainless-Lang') == 'python'
        template = await response.parse()
        assert_matches_type(APIResponseTemplate, template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncSent) -> None:
        async with async_client.templates.with_streaming_response.retrieve(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
        ) as response :
            assert not response.is_closed
            assert response.http_request.headers.get('X-Stainless-Lang') == 'python'

            template = await response.parse()
            assert_matches_type(APIResponseTemplate, template, path=['response'])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncSent) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
          await async_client.templates.with_raw_response.retrieve(
              id="",
          )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncSent) -> None:
        template = await async_client.templates.update(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
        )
        assert_matches_type(APIResponseTemplate, template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncSent) -> None:
        template = await async_client.templates.update(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
            category="MARKETING",
            definition=None,
            language=None,
            name="Updated Welcome Message",
            sandbox=False,
            submit_for_review=False,
            idempotency_key="req_abc123_retry1",
            x_profile_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(APIResponseTemplate, template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncSent) -> None:

        response = await async_client.templates.with_raw_response.update(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get('X-Stainless-Lang') == 'python'
        template = await response.parse()
        assert_matches_type(APIResponseTemplate, template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncSent) -> None:
        async with async_client.templates.with_streaming_response.update(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
        ) as response :
            assert not response.is_closed
            assert response.http_request.headers.get('X-Stainless-Lang') == 'python'

            template = await response.parse()
            assert_matches_type(APIResponseTemplate, template, path=['response'])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncSent) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
          await async_client.templates.with_raw_response.update(
              id="",
          )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncSent) -> None:
        template = await async_client.templates.list()
        assert_matches_type(AsyncTemplatesPage[Template], template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncSent) -> None:
        template = await async_client.templates.list(
            category="category",
            is_welcome_playground=True,
            page=1,
            page_size=1,
            search="search",
            status="status",
            x_profile_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(AsyncTemplatesPage[Template], template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncSent) -> None:

        response = await async_client.templates.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get('X-Stainless-Lang') == 'python'
        template = await response.parse()
        assert_matches_type(AsyncTemplatesPage[Template], template, path=['response'])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncSent) -> None:
        async with async_client.templates.with_streaming_response.list() as response :
            assert not response.is_closed
            assert response.http_request.headers.get('X-Stainless-Lang') == 'python'

            template = await response.parse()
            assert_matches_type(AsyncTemplatesPage[Template], template, path=['response'])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncSent) -> None:
        template = await async_client.templates.delete(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
        )
        assert template is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete_with_all_params(self, async_client: AsyncSent) -> None:
        template = await async_client.templates.delete(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
            delete_from_meta=False,
            sandbox=False,
            x_profile_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert template is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncSent) -> None:

        response = await async_client.templates.with_raw_response.delete(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get('X-Stainless-Lang') == 'python'
        template = await response.parse()
        assert template is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncSent) -> None:
        async with async_client.templates.with_streaming_response.delete(
            id="7ba7b820-9dad-11d1-80b4-00c04fd430c8",
        ) as response :
            assert not response.is_closed
            assert response.http_request.headers.get('X-Stainless-Lang') == 'python'

            template = await response.parse()
            assert template is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncSent) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
          await async_client.templates.with_raw_response.delete(
              id="",
          )