# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union
from typing_extensions import TypeAlias

from .stl_document import StlDocument
from .template_definition import TemplateDefinition

__all__ = ["AnyTemplateDefinition"]

AnyTemplateDefinition: TypeAlias = Union[TemplateDefinition, StlDocument]
