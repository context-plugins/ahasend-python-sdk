from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Kind(str, Enum):
    """What kind of value to send for this variable.

    - ``value``: text or a number that appears in the email, such as a
      first name.
    - ``condition``: used only to decide whether a part of the email is
      shown, for example "show this section if ``vip`` is set". It never
      appears in the email. To make it set, send a value that is not
      empty, such as ``true`` or ``"yes"``. To make it not set, leave it
      out or send ``""``, ``false``, ``0``, ``null``, ``[]`` or ``{}``. The strings
      ``"false"`` and ``"0"`` are not empty, so they make it set. A rule
      can also compare it, for example "show this section if ``plan``
      equals ``gold``"; then send a value that meets the rule to show
      the section.
    - ``list``: an array. A section of the email is repeated once for
      each element, for example one row per product in an order.
      ``item_fields`` names the fields each element should have."""

    VALUE = "value"
    CONDITION = "condition"
    LIST = "list"

    __str__ = str.__str__


KindOrStr: TypeAlias = Annotated[Kind | str, open_enum_validator(Kind)]
