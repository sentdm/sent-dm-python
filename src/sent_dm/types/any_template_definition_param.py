# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import TypeAlias

from .stl_document_param import StlDocumentParam
from .template_definition_param import TemplateDefinitionParam

__all__ = ["AnyTemplateDefinitionParam"]

AnyTemplateDefinitionParam: TypeAlias = Union[TemplateDefinitionParam, StlDocumentParam]
