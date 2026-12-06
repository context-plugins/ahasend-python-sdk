from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Code(str, Enum):
    """- ``sender_missing``: the campaign has no complete sender, or its domain was deleted.
    - ``lists_missing``: the campaign has no list that still exists.
    - ``subject_missing``: the campaign has no subject.
    - ``preheader_missing``: the campaign has no preview text.
    - ``design_missing``: the campaign has no design, or its design has no HTML.
    - ``text_broken``: the subject, the preview text or the design holds template syntax that cannot be rendered, so
        every message would fail.
    - ``text_unchecked``: the subject, the preview text and the design could not be checked right now. Nothing is wrong
        with them that is known; try again in a moment. Under load it can come and go between reads.
    - ``unsubscribe_link_missing``: the HTML does not use ``{{ unsubscribe_url }}``, with or without filters."""

    SENDER_MISSING = "sender_missing"
    LISTS_MISSING = "lists_missing"
    SUBJECT_MISSING = "subject_missing"
    PREHEADER_MISSING = "preheader_missing"
    DESIGN_MISSING = "design_missing"
    TEXT_BROKEN = "text_broken"
    TEXT_UNCHECKED = "text_unchecked"
    UNSUBSCRIBE_LINK_MISSING = "unsubscribe_link_missing"

    __str__ = str.__str__


CodeOrStr: TypeAlias = Annotated[Code | str, open_enum_validator(Code)]
