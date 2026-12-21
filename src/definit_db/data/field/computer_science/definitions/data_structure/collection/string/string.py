from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.data_structure.primitive.character import CHARACTER
from definit_db.data.field.computer_science.definitions.fundamental.storage import STORAGE
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.order import ORDER
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE
from definit_db.data.field.mathematics.definitions.fundamental.symbol import SYMBOL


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
{NUMBER.key.get_reference(phrase="numbers")}, {SYMBOL.key.get_reference(phrase="symbols")}, and whitespace.

---

The text `Hello` is a string made up of the {CHARACTER.key.get_reference(phrase="characters")} `H`, `e`, `l`, `l`, `o`
in that {ORDER.key.get_reference(phrase="order")}. To {STORAGE.key.get_reference(phrase="store")} it, each
{CHARACTER.key.get_reference(phrase="character")} is assigned a {NUMBER.key.get_reference(phrase="numerical value")}; for example, `H` may map to 72 and
`e` to 101, so
the string is recorded as the corresponding {SEQUENCE.key.get_reference(phrase="sequence")} of
{NUMBER.key.get_reference(phrase="numbers")} and can later be decoded back into the original text.
"""


STRING = _String(
    key=DefinitionKey(
        name="string",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["character string"],
)
