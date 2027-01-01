from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.ascii import ASCII
from definit_db.data.field.computer_science.bit import BIT
from definit_db.data.field.computer_science.character import CHARACTER
from definit_db.data.field.computer_science.character_encoding import CHARACTER_ENCODING
from definit_db.data.field.mathematics.set import SET
from definit_db.data.field.mathematics.symbol import SYMBOL


class _ExtendedAscii(Definition):
    plain_mentions = ("code", "points")

    def _get_content(self) -> str:
        return f"""
An extension of the {ASCII.key.get_reference(phrase="ASCII")} 
{CHARACTER_ENCODING.key.get_reference(phrase="character encoding")} standard that uses 8 
{BIT.key.get_reference(phrase="bits")} to represent 256 {CHARACTER.key.get_reference(phrase="characters")}, including 
additional {SYMBOL.key.get_reference(phrase="symbols")} and {CHARACTER.key.get_reference(phrase="characters")} from
various languages.

---

The first 128 code points match {ASCII.key.get_reference(phrase="ASCII")} exactly, so the value 65 still represents `A`.
The remaining 128 code points (values 128-255) are used for additional {SYMBOL.key.get_reference(phrase="symbols")},
such as accented letters and box-drawing
{CHARACTER.key.get_reference(phrase="characters")}.

:::question
What does extended {ASCII.key.get_reference(phrase="ASCII")} add compared to {ASCII.key.get_reference(phrase="ASCII")}?
- A) Nothing
- B) It replaces {ASCII.key.get_reference(phrase="ASCII")} entirely
- C) 16 {BIT.key.get_reference(phrase="bits")} instead of 7
- D) A second {SET.key.get_reference(phrase="set")} of 128 code points (values 128-255) for additional {SYMBOL.key.get_reference(phrase="symbols")}, while the first 128 match {ASCII.key.get_reference(phrase="ASCII")}
Correct: D
:::
"""


EXTENDED_ASCII = _ExtendedAscii(
    key=DefinitionKey(
        name="extended_ascii",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("high ASCII",),
)
