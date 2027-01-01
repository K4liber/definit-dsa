from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.bit import BIT
from definit_db.data.field.computer_science.bitwise_operation import BITWISE_OPERATION
from definit_db.data.field.computer_science.operation import OPERATION
from definit_db.data.field.computer_science.right_shift import RIGHT_SHIFT
from definit_db.data.field.computer_science.signed_integer import SIGNED_INTEGER
from definit_db.data.field.computer_science.twos_complement import TWOS_COMPLEMENT
from definit_db.data.field.mathematics.exponentiation import EXPONENTIATION
from definit_db.data.field.mathematics.result import RESULT


class _ArithmeticRightShift(Definition):
    plain_mentions = (
        "shift",
        "shifted",
        "shifting",
    )

    def _get_content(self) -> str:
        return f"""
A {BITWISE_OPERATION.key.get_reference("bitwise operation")} and a variant of
{RIGHT_SHIFT.key.get_reference("right shift")} that preserves the sign {BIT.key.get_reference()} when shifting
{SIGNED_INTEGER.key.get_reference(phrase="signed integers")}. Instead of filling the leftmost positions with
zeros, it replicates the sign
{BIT.key.get_reference(phrase="bit")}, maintaining the correct sign for negative
numbers in
{TWOS_COMPLEMENT.key.get_reference(phrase="two's complement")} representation. This
{OPERATION.key.get_reference()} effectively performs {SIGNED_INTEGER.key.get_reference(phrase="signed integer")}
division by {EXPONENTIATION.key.get_reference(phrase="powers")} of 2.

---

The 8-{BIT.key.get_reference(phrase="bit")} value 10110100 (-76 in
{TWOS_COMPLEMENT.key.get_reference(phrase="two's complement")}) shifted right by two with arithmetic shift
gives 11101101 (-19): two copies of the sign {BIT.key.get_reference(phrase="bit")} (1) enter from the left, preserving
the negative sign, and the {RESULT.key.get_reference(phrase="result")} is exactly -76 // 4. A logical shift on the same
{BIT.key.get_reference(phrase="bits")} would instead produce 00101101 (45), losing the sign.

:::question
In this example, how does arithmetic right shift preserve the sign?
- A) It always fills the leftmost {BIT.key.get_reference(phrase="bits")} with zeros
- B) It preserves the sign {BIT.key.get_reference(phrase="bit")} by replicating it into the leftmost positions
- C) It moves {BIT.key.get_reference(phrase="bits")} to the left
- D) It discards the sign {BIT.key.get_reference(phrase="bit")}
Correct: B
:::
"""


ARITHMETIC_RIGHT_SHIFT = _ArithmeticRightShift(
    DefinitionKey(name="arithmetic right shift", field=FieldName.COMPUTER_SCIENCE),
    aliases=("signed right shift", "SAR"),
)
