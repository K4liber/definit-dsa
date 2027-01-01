from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.ascii import ASCII
from definit_db.data.field.computer_science.bit import BIT
from definit_db.data.field.computer_science.byte import BYTE
from definit_db.data.field.computer_science.character import CHARACTER
from definit_db.data.field.computer_science.character_encoding import CHARACTER_ENCODING
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.computer_science.unicode import UNICODE
from definit_db.data.field.computer_science.utf import UTF


class _Utf8(Definition):
    plain_mentions = (
        "code",
        "meaning",
        "point",
        "unit",
        "units",
    )

    def _get_content(self) -> str:
        return f"""
A {UTF.key.get_reference(phrase="UTF")} {CHARACTER_ENCODING.key.get_reference(phrase="character encoding")} scheme that
uses 8-{BIT.key.get_reference(phrase="bit")} code units, meaning each unit is one
{BYTE.key.get_reference(phrase="byte")}. A {UNICODE.key.get_reference(phrase="Unicode")}
{CHARACTER.key.get_reference(phrase="character")} is encoded as 1 to 4 such units. It is backward compatible with
{ASCII.key.get_reference(phrase="ASCII")} and can represent any {CHARACTER.key.get_reference(phrase="character")} in the
{UNICODE.key.get_reference(phrase="Unicode")} standard.

---

The {CHARACTER.key.get_reference(phrase="character")} `A` (code point U+0041) is encoded as a
single 8-{BIT.key.get_reference(phrase="bit")} unit, matching its {ASCII.key.get_reference(phrase="ASCII")}
representation. The {CHARACTER.key.get_reference(phrase="character")} `€` (code point U+20AC) is encoded as three units,
while rarer {CHARACTER.key.get_reference(phrase="characters")} may need up to four units.

:::question
Why is {UTF.key.get_reference(phrase="UTF")}-8 backward compatible with {ASCII.key.get_reference(phrase="ASCII")}?
- A) Because it uses 16-{BIT.key.get_reference(phrase="bit")} units
- B) Because it only supports English
- C) Because {CHARACTER.key.get_reference(phrase="characters")} like `A` are encoded as a single 8-{BIT.key.get_reference(phrase="bit")} unit matching their {ASCII.key.get_reference(phrase="ASCII")} representation
- D) Because it {STORAGE.key.get_reference(phrase="stores")} text as images
Correct: C
:::
"""


UTF_8 = _Utf8(
    key=DefinitionKey(
        name="utf_8",
        field=FieldName.COMPUTER_SCIENCE,
    )
)
