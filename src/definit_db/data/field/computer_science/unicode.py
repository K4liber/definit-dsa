from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.character import CHARACTER
from definit_db.data.field.computer_science.character_encoding import CHARACTER_ENCODING
from definit_db.data.field.computer_science.hexadecimal_code import HEXADECIMAL_CODE
from definit_db.data.field.computer_science.operating_system import OPERATING_SYSTEM
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.digit import DIGIT
from definit_db.data.field.mathematics.symbol import SYMBOL
from definit_db.data.field.mathematics.uniqueness import UNIQUENESS


class _Unicode(Definition):
    plain_mentions = ("code", "point")

    def _get_content(self) -> str:
        return f"""
A standard that assigns a {UNIQUENESS.key.get_reference(phrase="unique")} number (a code point) to every
{CHARACTER.key.get_reference()}, regardless of the {OPERATING_SYSTEM.key.get_reference(phrase="system")}. It is not itself a
{CHARACTER_ENCODING.key.get_reference(phrase="character encoding")}; encoding schemes represent each code point in different ways.

---

Each {CHARACTER.key.get_reference(phrase="character")} is assigned a code point, written as U+ followed by a
{HEXADECIMAL_CODE.key.get_reference(phrase="hexadecimal")} number. For example, `A`
is assigned U+0041, the {DIGIT.key.get_reference(phrase="digit")} `0` is U+0030, and the
{SYMBOL.key.get_reference(phrase="symbol")} `€` is U+20AC. No two
{CHARACTER.key.get_reference(phrase="characters")} share the same code point.

:::question
Two systems use the same code point to `€`. Which option explains how Unicode helps?
- A) To compress text
- B) To replace all languages with English
- C) To {STORAGE.key.get_reference(phrase="store")} images
- D) To provide a {UNIQUENESS.key.get_reference(phrase="unique")} number for every {CHARACTER.key.get_reference(phrase="character")}, regardless of the system
Correct: D
:::
"""


UNICODE = _Unicode(
    key=DefinitionKey(
        name="unicode",
        field=FieldName.COMPUTER_SCIENCE,
    )
)
