# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

__all__ = ["StlListParam", "Section", "SectionItem"]


class SectionItem(TypedDict, total=False):
    id: Required[str]
    """Aliases: none.

    Group: Lists and pickers. Usage: Send it back as the answer when the option is
    picked. Keep it on every channel that has lists.
    """

    title: Required[str]
    """Aliases: Item title.

    Group: Lists and pickers. Usage: Map it to the option's text. Name the option;
    never remove it.
    """

    image: str
    """Aliases: Item image.

    Group: Lists and pickers. Usage: Map it to the Apple list picker item image
    (60×60 pt, 180 px @3x). Show a picture beside the option; drop it on Viber.
    """

    subtitle: str
    """Aliases: Item subtitle.

    Group: Lists and pickers. Usage: Map it to the WhatsApp list row description (72
    characters) or the Apple list picker item subtitle. Add a second line to the
    option; drop it on Viber.
    """


class Section(TypedDict, total=False):
    items: Required[Iterable[SectionItem]]
    """Aliases: Selectable replies, Items.

    Group: Lists and pickers. Usage: Map each item to one list option. Show the
    options to pick from; past a channel's count (Viber 2–5), drop the last items.
    """

    multiple: bool
    """Aliases: Multi-select.

    Group: Lists and pickers. Usage: Map it to the Apple per-section multi-select
    flag. Let the recipient pick more than one option; where a channel allows one
    pick only, a good candidate to remove.
    """

    title: str
    """Aliases: Section title.

    Group: Lists and pickers. Usage: Map it to the Apple list picker section title.
    Name a group of options; drop it where a channel has no sections.
    """


class StlListParam(TypedDict, total=False):
    """Aliases: List message, List picker.

    Group: Lists and pickers. Usage: Map it to the Viber list message or the Apple list picker; the body is the list's prompt. Let the recipient pick from a menu; elsewhere a good candidate to simplify into reply buttons or numbered lines in the body.
    """

    sections: Required[Iterable[Section]]
    """Aliases: Sections.

    Group: Lists and pickers. Usage: Map each item to an Apple list picker section;
    Viber takes one section. Group the options; merge them into one section where a
    channel has no sections.
    """
