from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TemplateEditor(str, Enum):
    """The editor the template is designed with. It never changes after the template is created.

    - ``advanced``: designed in MJML, with the dashboard's advanced editor.
    - ``simple``: designed with the dashboard's simple editor. Its HTML is
      made from the design and can be read but not changed through the API.
    - ``html``: an HTML template, uploaded or written by hand."""

    ADVANCED = "advanced"
    SIMPLE = "simple"
    HTML = "html"

    __str__ = str.__str__


TemplateEditorOrStr: TypeAlias = Annotated[TemplateEditor | str, open_enum_validator(TemplateEditor)]
