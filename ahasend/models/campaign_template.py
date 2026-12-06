from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.template_editor import TemplateEditorOrStr
from .template_content import TemplateContent, TemplateContentDict


class CampaignTemplate(SdkBaseModel):
    """A design a campaign copies when it is made from it. A campaign template has no draft, no versions, no subject and
    no sender; the campaign owns its subject and sender."""

    object_: Literal["campaign_template"] = Field(default="campaign_template", alias="object")
    """Object type identifier"""

    id: UUID
    """Campaign template ID"""

    created_at: RFC3339DateTime
    """When the campaign template was created"""

    updated_at: RFC3339DateTime
    """When the campaign template last changed"""

    name: str
    """Campaign template name, as it appears in the dashboard"""

    editor: TemplateEditorOrStr
    """The editor the template is designed with. It never changes after the template is created.

    - ``advanced``: designed in MJML, with the dashboard's advanced editor.
    - ``simple``: designed with the dashboard's simple editor. Its HTML is
      made from the design and can be read but not changed through the API.
    - ``html``: an HTML template, uploaded or written by hand."""

    content: OptionalNullable[TemplateContent] = UNSET
    """The content. Null when the campaign template has neither HTML nor text, as for one created without content. A
    campaign can be made from the campaign template only once it has HTML. List Campaign Templates leaves this field
    out; every other operation that returns a CampaignTemplate sets it."""


class CampaignTemplateDict(TypedDict):
    object_: Literal["campaign_template"]
    id: UUID
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    name: str
    editor: TemplateEditorOrStr
    content: NotRequired[TemplateContentDict | None]
