from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.binary_representation import BINARY_REPRESENTATION
from definit_db.data.field.computer_science.bit import BIT
from definit_db.data.field.computer_science.bitwise_operation import BITWISE_OPERATION
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.operation import OPERATION
from definit_db.data.field.computer_science.right_shift import RIGHT_SHIFT
from definit_db.data.field.computer_science.unsigned_integer import UNSIGNED_INTEGER
from definit_db.data.field.mathematics.exponentiation import EXPONENTIATION
from definit_db.data.field.mathematics.integer import INTEGER
from definit_db.data.field.mathematics.randomness import RANDOMNESS


class _LogicalRightShift(Definition):
    plain_mentions = (
        "shift",
        "shifted",
    )

    def _get_content(self) -> str:
        return f"""
A {BITWISE_OPERATION.key.get_reference("bitwise operation")} 
and a variant of {RIGHT_SHIFT.key.get_reference("right shift")} that always fills the 
leftmost {BIT.key.get_reference("bits")} with zeros, regardless of the sign of the 
{INTEGER.key.get_reference()}. This {OPERATION.key.get_reference()} treats the 
{BINARY_REPRESENTATION.key.get_reference("binary representation")} as an
{UNSIGNED_INTEGER.key.get_reference(phrase="unsigned")} value,
making it suitable for {UNSIGNED_INTEGER.key.get_reference(phrase="unsigned integer")} division by
{EXPONENTIATION.key.get_reference(phrase="powers")} of 2.

---

The 8-{BIT.key.get_reference(phrase="bit")} value 10000000 (128 as
{UNSIGNED_INTEGER.key.get_reference(phrase="unsigned")}) shifted right by two with logical shift
gives 00100000 (32): two zeros enter from the left, and the original sign {BIT.key.get_reference(phrase="bit")} is
treated as ordinary {DATA.key.get_reference(phrase="data")}.

:::question
What fills the vacated leftmost positions in a logical right shift?
- A) Copies of the sign {BIT.key.get_reference(phrase="bit")}
- B) Ones
- C) Zeros, regardless of the sign
- D) {RANDOMNESS.key.get_reference(phrase="Random")} {BIT.key.get_reference(phrase="bits")}
Correct: C
:::
"""


LOGICAL_RIGHT_SHIFT = _LogicalRightShift(
    DefinitionKey(name="logical right shift", field=FieldName.COMPUTER_SCIENCE),
    aliases=["unsigned right shift", "zero-fill right shift"],
)
