from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.binary_representation import BINARY_REPRESENTATION
from definit_db.data.field.computer_science.bit import BIT
from definit_db.data.field.mathematics.digit import DIGIT
from definit_db.data.field.mathematics.exponentiation import EXPONENTIATION
from definit_db.data.field.mathematics.radix import RADIX


class _BinaryFractions(Definition):
    forms = ("binary fraction",)

    plain_mentions = ("point",)

    def _get_content(self) -> str:
        return f"""
A way to represent fractional numbers
using {BINARY_REPRESENTATION.key.get_reference("binary representation")}. In binary fractions, 
{BIT.key.get_reference("bits")} to the right of a {BINARY_REPRESENTATION.key.get_reference(phrase="binary")} point
represent negative {EXPONENTIATION.key.get_reference(phrase="powers")} of 2
(1/2, 1/4, 1/8, etc.), similar to how {DIGIT.key.get_reference(phrase="digits")} after a decimal point in
{RADIX.key.get_reference(phrase="base")}-10 represent 
negative {EXPONENTIATION.key.get_reference(phrase="powers")} of 10.

---

The binary fraction 0.101 represents 1/2 + 0/4 + 1/8 = 5/8.

:::question
In {BINARY_REPRESENTATION.key.get_reference(phrase="binary")} fractions, {BIT.key.get_reference(phrase="bits")} right of the {BINARY_REPRESENTATION.key.get_reference(phrase="binary")} point represent negative {EXPONENTIATION.key.get_reference(phrase="powers")} of 2 (1/2, 1/4, 1/8). What does the {BINARY_REPRESENTATION.key.get_reference(phrase="binary")} fraction 0.101 represent?
- A) 1/2 + 1/4 + 1/8
- B) 5/10
- C) 101/100
- D) 1/2 + 0/4 + 1/8 = 5/8
Correct: D
:::
"""


BINARY_FRACTIONS = _BinaryFractions(DefinitionKey(name="binary fractions", field=FieldName.COMPUTER_SCIENCE))
