from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .address import Address, AddressDict
from .enums.template_editor import TemplateEditorOrStr
from .template_content import TemplateContent, TemplateContentDict
from .template_variable import TemplateVariable, TemplateVariableDict


class Template(SdkBaseModel):
    object_: Literal["template"] = Field(default="template", alias="object")
    """Object type identifier"""

    id: UUID
    """Pass as ``template_id`` to `Create Template Message
    <https://ahasend.com/docs/api-reference/messages/create-template-message>`__ to send this template"""

    created_at: RFC3339DateTime
    """When the template was created"""

    updated_at: RFC3339DateTime
    """When the template's name or published content last changed"""

    name: str
    """Template name, as it appears in the dashboard"""

    subject: str
    """The published subject, set on the template page. Empty until one is published, and overridden by a send that
    names its own ``subject``."""

    preheader: str
    """The published preview text, injected into the delivered HTML when it is set"""

    variables: list[TemplateVariable]
    """Every variable the design uses. A send of this template takes the values only from each recipient's
    ``substitutions``. Every recipient must give a value for each required variable; if one does not, the request is
    rejected and no message is sent. Each variable's ``kind`` says what shape of value to send."""

    from_: Address | None = Field(alias="from")
    """The default sender, used by a send that names no ``from``. Null when the template has none, and then every send
    must name one."""

    reply_to: Address | None
    """The default reply-to address, used by a send that sets no reply-to, also one that names its own ``from``. Null
    when the template has none. It has the shape of a send request's ``reply_to``; its ``name`` is always empty."""

    editor: TemplateEditorOrStr
    """The editor the template is designed with. It never changes after the template is created.

    - ``advanced``: designed in MJML, with the dashboard's advanced editor.
    - ``simple``: designed with the dashboard's simple editor. Its HTML is
      made from the design and can be read but not changed through the API.
    - ``html``: an HTML template, uploaded or written by hand."""

    has_draft: bool
    """Whether the template has a draft, changes saved in the dashboard or through the API that are not published yet.
    Get Template Draft returns it."""

    content: OptionalNullable[TemplateContent] = UNSET
    """The published content. Null when the published copy has no body, as for a template that was never published. List
    Templates leaves this field out; every other operation that returns a Template sets it."""


class TemplateDict(TypedDict):
    object_: Literal["template"]
    id: UUID
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    name: str
    subject: str
    preheader: str
    variables: list[TemplateVariableDict]
    from_: AddressDict | None
    reply_to: AddressDict | None
    editor: TemplateEditorOrStr
    has_draft: bool
    content: NotRequired[TemplateContentDict | None]
