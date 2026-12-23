# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import TypeVar, cast, Optional, Generic, List

from ._models import BaseModel, GenericModel

from typing_extensions import override

import re
from typing_extensions import TypedDict, Literal, Annotated, Protocol, runtime_checkable

from httpx import URL, Response

from ._models import BaseModel
from ._utils import PropertyInfo, is_mapping
from ._base_client import BasePage, BaseSyncPage, BaseAsyncPage, PageInfo

__all__ = ["ContactsPageData", "ContactsPagePagination", "SyncContactsPage", "AsyncContactsPage", "ConversationsPageData", "ConversationsPagePagination", "SyncConversationsPage", "AsyncConversationsPage", "TemplatesPageData", "TemplatesPagePagination", "SyncTemplatesPage", "AsyncTemplatesPage", "WebhooksPageData", "WebhooksPagePagination", "SyncWebhooksPage", "AsyncWebhooksPage", "WebhookEventsPageData", "WebhookEventsPagePagination", "SyncWebhookEventsPage", "AsyncWebhookEventsPage", "CallsPageData", "CallsPagePagination", "SyncCallsPage", "AsyncCallsPage", "VoiceAgentsPageData", "VoiceAgentsPagePagination", "SyncVoiceAgentsPage", "AsyncVoiceAgentsPage", "SenderProfilesPageData", "SenderProfilesPagePagination", "SyncSenderProfilesPage", "AsyncSenderProfilesPage"]

_T = TypeVar('_T')

class ContactsPagePagination(BaseModel):
    has_more: Optional[bool] = None

    page: Optional[int] = None

    page_size: Optional[int] = None

    total_count: Optional[int] = None

    total_pages: Optional[int] = None

class ContactsPageData(GenericModel, Generic[_T]):
    contacts: Optional[List[_T]] = None

    pagination: Optional[ContactsPagePagination] = None

class SyncContactsPage(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    data: Optional[ContactsPageData[_T]] = None

    @override
    def _get_page_items(self) -> List[_T]:
        contacts = None
        if self.data is not None :
          if self.data.contacts is not None :
            contacts = self.data.contacts
        if not contacts:
            return []
        return contacts

    @override
    def has_next_page(self) -> bool:
        has_more = None
        if self.data is not None :
          if self.data.pagination is not None :
            if self.data.pagination.has_more is not None :
              has_more = self.data.pagination.has_more
        if has_more is not None and has_more is False:
          return False

        return super().has_next_page()

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast('int | None', self._options.params.get("page")) or 1

        return PageInfo(params={
            "page": last_page + 1
        })

class AsyncContactsPage(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    data: Optional[ContactsPageData[_T]] = None

    @override
    def _get_page_items(self) -> List[_T]:
        contacts = None
        if self.data is not None :
          if self.data.contacts is not None :
            contacts = self.data.contacts
        if not contacts:
            return []
        return contacts

    @override
    def has_next_page(self) -> bool:
        has_more = None
        if self.data is not None :
          if self.data.pagination is not None :
            if self.data.pagination.has_more is not None :
              has_more = self.data.pagination.has_more
        if has_more is not None and has_more is False:
          return False

        return super().has_next_page()

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast('int | None', self._options.params.get("page")) or 1

        return PageInfo(params={
            "page": last_page + 1
        })

class ConversationsPagePagination(BaseModel):
    has_more: Optional[bool] = None

    page: Optional[int] = None

    page_size: Optional[int] = None

    total_count: Optional[int] = None

    total_pages: Optional[int] = None

class ConversationsPageData(GenericModel, Generic[_T]):
    messages: Optional[List[_T]] = None

    pagination: Optional[ConversationsPagePagination] = None

class SyncConversationsPage(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    data: Optional[ConversationsPageData[_T]] = None

    @override
    def _get_page_items(self) -> List[_T]:
        messages = None
        if self.data is not None :
          if self.data.messages is not None :
            messages = self.data.messages
        if not messages:
            return []
        return messages

    @override
    def has_next_page(self) -> bool:
        has_more = None
        if self.data is not None :
          if self.data.pagination is not None :
            if self.data.pagination.has_more is not None :
              has_more = self.data.pagination.has_more
        if has_more is not None and has_more is False:
          return False

        return super().has_next_page()

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast('int | None', self._options.params.get("page")) or 1

        return PageInfo(params={
            "page": last_page + 1
        })

class AsyncConversationsPage(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    data: Optional[ConversationsPageData[_T]] = None

    @override
    def _get_page_items(self) -> List[_T]:
        messages = None
        if self.data is not None :
          if self.data.messages is not None :
            messages = self.data.messages
        if not messages:
            return []
        return messages

    @override
    def has_next_page(self) -> bool:
        has_more = None
        if self.data is not None :
          if self.data.pagination is not None :
            if self.data.pagination.has_more is not None :
              has_more = self.data.pagination.has_more
        if has_more is not None and has_more is False:
          return False

        return super().has_next_page()

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast('int | None', self._options.params.get("page")) or 1

        return PageInfo(params={
            "page": last_page + 1
        })

class TemplatesPagePagination(BaseModel):
    has_more: Optional[bool] = None

    page: Optional[int] = None

    page_size: Optional[int] = None

    total_count: Optional[int] = None

    total_pages: Optional[int] = None

class TemplatesPageData(GenericModel, Generic[_T]):
    pagination: Optional[TemplatesPagePagination] = None

    templates: Optional[List[_T]] = None

class SyncTemplatesPage(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    data: Optional[TemplatesPageData[_T]] = None

    @override
    def _get_page_items(self) -> List[_T]:
        templates = None
        if self.data is not None :
          if self.data.templates is not None :
            templates = self.data.templates
        if not templates:
            return []
        return templates

    @override
    def has_next_page(self) -> bool:
        has_more = None
        if self.data is not None :
          if self.data.pagination is not None :
            if self.data.pagination.has_more is not None :
              has_more = self.data.pagination.has_more
        if has_more is not None and has_more is False:
          return False

        return super().has_next_page()

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast('int | None', self._options.params.get("page")) or 1

        return PageInfo(params={
            "page": last_page + 1
        })

class AsyncTemplatesPage(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    data: Optional[TemplatesPageData[_T]] = None

    @override
    def _get_page_items(self) -> List[_T]:
        templates = None
        if self.data is not None :
          if self.data.templates is not None :
            templates = self.data.templates
        if not templates:
            return []
        return templates

    @override
    def has_next_page(self) -> bool:
        has_more = None
        if self.data is not None :
          if self.data.pagination is not None :
            if self.data.pagination.has_more is not None :
              has_more = self.data.pagination.has_more
        if has_more is not None and has_more is False:
          return False

        return super().has_next_page()

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast('int | None', self._options.params.get("page")) or 1

        return PageInfo(params={
            "page": last_page + 1
        })

class WebhooksPagePagination(BaseModel):
    has_more: Optional[bool] = None

    page: Optional[int] = None

    page_size: Optional[int] = None

    total_count: Optional[int] = None

    total_pages: Optional[int] = None

class WebhooksPageData(GenericModel, Generic[_T]):
    pagination: Optional[WebhooksPagePagination] = None

    webhooks: Optional[List[_T]] = None

class SyncWebhooksPage(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    data: Optional[WebhooksPageData[_T]] = None

    @override
    def _get_page_items(self) -> List[_T]:
        webhooks = None
        if self.data is not None :
          if self.data.webhooks is not None :
            webhooks = self.data.webhooks
        if not webhooks:
            return []
        return webhooks

    @override
    def has_next_page(self) -> bool:
        has_more = None
        if self.data is not None :
          if self.data.pagination is not None :
            if self.data.pagination.has_more is not None :
              has_more = self.data.pagination.has_more
        if has_more is not None and has_more is False:
          return False

        return super().has_next_page()

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast('int | None', self._options.params.get("page")) or 1

        return PageInfo(params={
            "page": last_page + 1
        })

class AsyncWebhooksPage(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    data: Optional[WebhooksPageData[_T]] = None

    @override
    def _get_page_items(self) -> List[_T]:
        webhooks = None
        if self.data is not None :
          if self.data.webhooks is not None :
            webhooks = self.data.webhooks
        if not webhooks:
            return []
        return webhooks

    @override
    def has_next_page(self) -> bool:
        has_more = None
        if self.data is not None :
          if self.data.pagination is not None :
            if self.data.pagination.has_more is not None :
              has_more = self.data.pagination.has_more
        if has_more is not None and has_more is False:
          return False

        return super().has_next_page()

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast('int | None', self._options.params.get("page")) or 1

        return PageInfo(params={
            "page": last_page + 1
        })

class WebhookEventsPagePagination(BaseModel):
    has_more: Optional[bool] = None

    page: Optional[int] = None

    page_size: Optional[int] = None

    total_count: Optional[int] = None

    total_pages: Optional[int] = None

class WebhookEventsPageData(GenericModel, Generic[_T]):
    events: Optional[List[_T]] = None

    pagination: Optional[WebhookEventsPagePagination] = None

class SyncWebhookEventsPage(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    data: Optional[WebhookEventsPageData[_T]] = None

    @override
    def _get_page_items(self) -> List[_T]:
        events = None
        if self.data is not None :
          if self.data.events is not None :
            events = self.data.events
        if not events:
            return []
        return events

    @override
    def has_next_page(self) -> bool:
        has_more = None
        if self.data is not None :
          if self.data.pagination is not None :
            if self.data.pagination.has_more is not None :
              has_more = self.data.pagination.has_more
        if has_more is not None and has_more is False:
          return False

        return super().has_next_page()

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast('int | None', self._options.params.get("page")) or 1

        return PageInfo(params={
            "page": last_page + 1
        })

class AsyncWebhookEventsPage(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    data: Optional[WebhookEventsPageData[_T]] = None

    @override
    def _get_page_items(self) -> List[_T]:
        events = None
        if self.data is not None :
          if self.data.events is not None :
            events = self.data.events
        if not events:
            return []
        return events

    @override
    def has_next_page(self) -> bool:
        has_more = None
        if self.data is not None :
          if self.data.pagination is not None :
            if self.data.pagination.has_more is not None :
              has_more = self.data.pagination.has_more
        if has_more is not None and has_more is False:
          return False

        return super().has_next_page()

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast('int | None', self._options.params.get("page")) or 1

        return PageInfo(params={
            "page": last_page + 1
        })

class CallsPagePagination(BaseModel):
    has_more: Optional[bool] = None

    page: Optional[int] = None

    page_size: Optional[int] = None

    total_count: Optional[int] = None

    total_pages: Optional[int] = None

class CallsPageData(GenericModel, Generic[_T]):
    calls: Optional[List[_T]] = None

    pagination: Optional[CallsPagePagination] = None

class SyncCallsPage(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    data: Optional[CallsPageData[_T]] = None

    @override
    def _get_page_items(self) -> List[_T]:
        calls = None
        if self.data is not None :
          if self.data.calls is not None :
            calls = self.data.calls
        if not calls:
            return []
        return calls

    @override
    def has_next_page(self) -> bool:
        has_more = None
        if self.data is not None :
          if self.data.pagination is not None :
            if self.data.pagination.has_more is not None :
              has_more = self.data.pagination.has_more
        if has_more is not None and has_more is False:
          return False

        return super().has_next_page()

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast('int | None', self._options.params.get("page")) or 1

        return PageInfo(params={
            "page": last_page + 1
        })

class AsyncCallsPage(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    data: Optional[CallsPageData[_T]] = None

    @override
    def _get_page_items(self) -> List[_T]:
        calls = None
        if self.data is not None :
          if self.data.calls is not None :
            calls = self.data.calls
        if not calls:
            return []
        return calls

    @override
    def has_next_page(self) -> bool:
        has_more = None
        if self.data is not None :
          if self.data.pagination is not None :
            if self.data.pagination.has_more is not None :
              has_more = self.data.pagination.has_more
        if has_more is not None and has_more is False:
          return False

        return super().has_next_page()

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast('int | None', self._options.params.get("page")) or 1

        return PageInfo(params={
            "page": last_page + 1
        })

class VoiceAgentsPagePagination(BaseModel):
    has_more: Optional[bool] = None

    page: Optional[int] = None

    page_size: Optional[int] = None

    total_count: Optional[int] = None

    total_pages: Optional[int] = None

class VoiceAgentsPageData(GenericModel, Generic[_T]):
    agents: Optional[List[_T]] = None

    pagination: Optional[VoiceAgentsPagePagination] = None

class SyncVoiceAgentsPage(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    data: Optional[VoiceAgentsPageData[_T]] = None

    @override
    def _get_page_items(self) -> List[_T]:
        agents = None
        if self.data is not None :
          if self.data.agents is not None :
            agents = self.data.agents
        if not agents:
            return []
        return agents

    @override
    def has_next_page(self) -> bool:
        has_more = None
        if self.data is not None :
          if self.data.pagination is not None :
            if self.data.pagination.has_more is not None :
              has_more = self.data.pagination.has_more
        if has_more is not None and has_more is False:
          return False

        return super().has_next_page()

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast('int | None', self._options.params.get("page")) or 1

        return PageInfo(params={
            "page": last_page + 1
        })

class AsyncVoiceAgentsPage(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    data: Optional[VoiceAgentsPageData[_T]] = None

    @override
    def _get_page_items(self) -> List[_T]:
        agents = None
        if self.data is not None :
          if self.data.agents is not None :
            agents = self.data.agents
        if not agents:
            return []
        return agents

    @override
    def has_next_page(self) -> bool:
        has_more = None
        if self.data is not None :
          if self.data.pagination is not None :
            if self.data.pagination.has_more is not None :
              has_more = self.data.pagination.has_more
        if has_more is not None and has_more is False:
          return False

        return super().has_next_page()

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast('int | None', self._options.params.get("page")) or 1

        return PageInfo(params={
            "page": last_page + 1
        })

class SenderProfilesPagePagination(BaseModel):
    has_more: Optional[bool] = None

    page: Optional[int] = None

    page_size: Optional[int] = None

    total_count: Optional[int] = None

    total_pages: Optional[int] = None

class SenderProfilesPageData(GenericModel, Generic[_T]):
    pagination: Optional[SenderProfilesPagePagination] = None

    sender_profiles: Optional[List[_T]] = None

class SyncSenderProfilesPage(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    data: Optional[SenderProfilesPageData[_T]] = None

    @override
    def _get_page_items(self) -> List[_T]:
        sender_profiles = None
        if self.data is not None :
          if self.data.sender_profiles is not None :
            sender_profiles = self.data.sender_profiles
        if not sender_profiles:
            return []
        return sender_profiles

    @override
    def has_next_page(self) -> bool:
        has_more = None
        if self.data is not None :
          if self.data.pagination is not None :
            if self.data.pagination.has_more is not None :
              has_more = self.data.pagination.has_more
        if has_more is not None and has_more is False:
          return False

        return super().has_next_page()

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast('int | None', self._options.params.get("page")) or 1

        return PageInfo(params={
            "page": last_page + 1
        })

class AsyncSenderProfilesPage(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    data: Optional[SenderProfilesPageData[_T]] = None

    @override
    def _get_page_items(self) -> List[_T]:
        sender_profiles = None
        if self.data is not None :
          if self.data.sender_profiles is not None :
            sender_profiles = self.data.sender_profiles
        if not sender_profiles:
            return []
        return sender_profiles

    @override
    def has_next_page(self) -> bool:
        has_more = None
        if self.data is not None :
          if self.data.pagination is not None :
            if self.data.pagination.has_more is not None :
              has_more = self.data.pagination.has_more
        if has_more is not None and has_more is False:
          return False

        return super().has_next_page()

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast('int | None', self._options.params.get("page")) or 1

        return PageInfo(params={
            "page": last_page + 1
        })