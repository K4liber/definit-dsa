from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.bit import BIT
from definit_db.data.field.computer_science.character import CHARACTER
from definit_db.data.field.computer_science.character_encoding import CHARACTER_ENCODING
from definit_db.data.field.mathematics.digit import DIGIT


class _Ascii(Definition):
    forms = ("ASCII",)

    plain_mentions = ("space",)

    def _get_content(self) -> str:
        return f"""
ASCII is a {CHARACTER_ENCODING.key.get_reference(phrase="character encoding")} standard that uses 7 
{BIT.key.get_reference(phrase="bits")} to represent 128 {CHARACTER.key.get_reference(phrase="characters")}, 
including letters, {DIGIT.key.get_reference(phrase="digits")}, punctuation marks, and control
{CHARACTER.key.get_reference(phrase="characters")}.

---

In ASCII, the uppercase letter `A` is assigned the value 65, `B` is 66, the
{DIGIT.key.get_reference(phrase="digit")} `0` is 48, and the space
{CHARACTER.key.get_reference(phrase="character")} is 32. Since only 7 {BIT.key.get_reference(phrase="bits")} are used,
the highest assignable value is 127.

:::question
How many {CHARACTER.key.get_reference(phrase="characters")} can ASCII represent, and why?
- A) 256, because it uses 8 {BIT.key.get_reference(phrase="bits")}
- B) 128, because it uses 7 {BIT.key.get_reference(phrase="bits")}
- C) 64, because it uses 6 {BIT.key.get_reference(phrase="bits")}
- D) Any number
Correct: B
:::
"""


ASCII = _Ascii(
    key=DefinitionKey(
        name="ascii",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("American Standard Code for Information Interchange",),
)
