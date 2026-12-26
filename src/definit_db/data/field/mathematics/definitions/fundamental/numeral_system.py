from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.fundamental.binary_representation import BINARY_REPRESENTATION
from definit_db.data.field.mathematics.definitions.fundamental.distinctness import DISTINCTNESS
from definit_db.data.field.mathematics.definitions.fundamental.exponentiation import EXPONENTIATION
from definit_db.data.field.mathematics.definitions.fundamental.radix import RADIX
from definit_db.data.field.mathematics.definitions.fundamental.set import SET
from definit_db.data.field.mathematics.definitions.fundamental.symbol import SYMBOL


class _NumeralSystem(Definition):
    forms = ("numeral systems",)

    def _get_content(self) -> str:
        return f"""
A method for representing numbers
using a {SET.key.get_reference(phrase="set")} of {SYMBOL.key.get_reference(phrase="symbols")} and rules. Positional
numeral systems are characterized 
by their {RADIX.key.get_reference("radix")} — the count of {DISTINCTNESS.key.get_reference(phrase="distinct")} 
{SYMBOL.key.get_reference(phrase="symbols")} available.

---

Decimal is a numeral system with {RADIX.key.get_reference("radix")} 10: it uses
{SYMBOL.key.get_reference(phrase="symbols")} 0–9 and each position represents a
{EXPONENTIATION.key.get_reference(phrase="power")} of 10.

{BINARY_REPRESENTATION.key.get_reference(phrase="Binary")} is a numeral system with {RADIX.key.get_reference("radix")} 2: it uses only
0 and 1. The number ten is written as 1010.
"""


NUMERAL_SYSTEM = _NumeralSystem(
    key=DefinitionKey(
        name="numeral system",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["number system"],
)
