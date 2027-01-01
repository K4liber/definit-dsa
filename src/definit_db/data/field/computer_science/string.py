from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.character import CHARACTER
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.computer_science.whitespace import WHITESPACE
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.set import SET
from definit_db.data.field.mathematics.symbol import SYMBOL


class _String(Definition):
    forms = ("strings",)

    plain_mentions = (
        "decoded",
        "map",
        "variable",
    )

    def _get_content(self) -> str:
        return f"""
A {SEQUENCE.key.get_reference(phrase="sequence")} of {CHARACTER.key.get_reference(phrase="characters")}, typically 
used to represent text. Strings can be of variable length and can contain letters, 
numbers, {SYMBOL.key.get_reference(phrase="symbols")}, and {WHITESPACE.key.get_reference(phrase="whitespace")}.

---

The text `Hello` is a string made up of the {CHARACTER.key.get_reference(phrase="characters")} `H`, `e`, `l`, `l`, `o`
in that {ORDER.key.get_reference(phrase="order")}. To {STORAGE.key.get_reference(phrase="store")} it, each
{CHARACTER.key.get_reference(phrase="character")} is assigned a numerical value; for example, `H` may map to 72 and
`e` to 101, so
the string is recorded as the corresponding {SEQUENCE.key.get_reference(phrase="sequence")} of
numbers and can later be decoded back into the original text.

:::question
In this example, what kind of structure is a string?
- A) A {SET.key.get_reference(phrase="set")} of {CHARACTER.key.get_reference(phrase="characters")}
- B) A {SEQUENCE.key.get_reference(phrase="sequence")} of {CHARACTER.key.get_reference(phrase="characters")}
- C) A single {CHARACTER.key.get_reference(phrase="character")}
- D) A number
Correct: B
:::
"""


STRING = _String(
    key=DefinitionKey(
        name="string",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["character string"],
)
