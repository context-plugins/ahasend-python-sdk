from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

JsonValueContact: TypeAlias = Annotated[bool | str | float | Unknown, Field(union_mode="left_to_right")]
"""Any recursively nested JSON value stored in a contact attribute"""

JsonValueContactDict: TypeAlias = bool | str | float
