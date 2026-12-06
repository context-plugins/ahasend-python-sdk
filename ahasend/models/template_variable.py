from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.kind import KindOrStr


class TemplateVariable(SdkBaseModel):
    name: str
    """Variable name as the design writes it, for example ``first_name``"""

    required: bool
    """Whether each recipient of a send has to supply a value for this variable. A variable the design wraps in a
    fallback is not required.

    ``email`` and ``unsubscribe_url`` are never required: the send supplies them for each recipient and replaces a value
    the recipient gives. ``email`` is the recipient's address. ``unsubscribe_url`` is a link made for the recipient, and
    the message then carries ``List-Unsubscribe`` and ``List-Unsubscribe-Post`` headers for it; a ``List-Unsubscribe``
    or ``List-Unsubscribe-Post`` in the request's ``headers`` is dropped."""

    kind: KindOrStr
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

    item_fields: Optional[list[str]] = UNSET
    """Only for a ``list`` variable. The fields the repeated section uses from each element. Send each element as an
    object with these fields. A field an element does not have is taken from the variable of the same name in
    ``substitutions``, if there is one.

    For example, if ``items`` has ``item_fields`` ``["name", "price"]``, send:

    ```json
    {
      "items": [
        {"name": "Linen shirt", "price": "€49"},
        {"name": "Canvas tote", "price": "€19"}
      ]
    }
    ```

    A section that shows each element as it is, such as a list of tags, uses the field ``value``. If ``item_fields`` is
    ``["value"]``, you can send plain values, such as ``["new", "sale"]``. Empty when the section uses nothing from its
    elements: send one element, of any kind, for each time the section repeats."""


class TemplateVariableDict(TypedDict):
    name: str
    required: bool
    kind: KindOrStr
    item_fields: NotRequired[list[str]]
