from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.data_structure.primitive.character import CHARACTER


class _Whitespace(Definition):
    plain_mentions = ("space",)

    def _get_content(self) -> str:
        return f"""
Whitespace consists of {CHARACTER.key.get_reference(phrase="characters")} that separate text or change its layout
without showing a visible mark.

---

The space between `red` and `blue` in `red blue` is whitespace. A tab or a line break is also whitespace.
"""


WHITESPACE = _Whitespace(
    key=DefinitionKey(name="whitespace", field=FieldName.COMPUTER_SCIENCE),
)
