from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.byte import BYTE
from definit_db.data.field.computer_science.character import CHARACTER
from definit_db.data.field.computer_science.character_encoding import CHARACTER_ENCODING
from definit_db.data.field.computer_science.unicode import UNICODE
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _Utf(Definition):
    forms = ("UTF",)

    plain_mentions = (
        "code",
        "point",
        "points",
    )

    def _get_content(self) -> str:
        return f"""
UTF is a family of {CHARACTER_ENCODING.key.get_reference(phrase="character encoding")} schemes that represent
{UNICODE.key.get_reference(phrase="Unicode")} {CHARACTER.key.get_reference(phrase="characters")} using
{SEQUENCE.key.get_reference(phrase="sequences")} of {BYTE.key.get_reference(phrase="bytes")}. The number of {BYTE.key.get_reference(phrase="bytes")} depends
on the particular scheme and {CHARACTER.key.get_reference(phrase="character")}.

---

In one common UTF scheme, the {CHARACTER.key.get_reference(phrase="character")} `A` (code point U+0041) is represented by a single
{BYTE.key.get_reference(phrase="byte")}, while `€`
(code point U+20AC) requires three {BYTE.key.get_reference(phrase="bytes")}.
{CHARACTER.key.get_reference(phrase="Characters")} with higher code points may
need up to four {BYTE.key.get_reference(phrase="bytes")} in that scheme, so the number of
{BYTE.key.get_reference(phrase="bytes")} per
{CHARACTER.key.get_reference(phrase="character")} varies.

:::question
Under the same {CHARACTER_ENCODING.key.get_reference(phrase="character encoding")}, how many {BYTE.key.get_reference(phrase="bytes")} does the text `A€` require?
- A) 2
- B) 3
- C) 4
- D) 6
Correct: C
:::
"""


UTF = _Utf(
    key=DefinitionKey(
        name="utf",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["Unicode Transformation Format"],
)
