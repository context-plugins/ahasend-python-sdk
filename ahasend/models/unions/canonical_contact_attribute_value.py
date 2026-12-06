from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Date, RFC3339DateTime, Unknown

CanonicalContactAttributeValue: TypeAlias = Annotated[
    Date | RFC3339DateTime | bool | str | float | Unknown, Field(union_mode="left_to_right")
]
"""A non-null contact attribute value. The account's declared attribute definition selects the accepted member:
``string`` accepts a JSON string, ``number`` a finite JSON number, ``boolean`` a JSON boolean, ``date`` a strict ISO
``YYYY-MM-DD`` string, and ``timestamp`` an RFC3339 string. The server rejects values whose JSON type or format does not
match that definition."""

CanonicalContactAttributeValueDict: TypeAlias = Date | RFC3339DateTime | bool | str | float
