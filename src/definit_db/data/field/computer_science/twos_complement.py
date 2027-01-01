from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.binary_representation import BINARY_REPRESENTATION
from definit_db.data.field.computer_science.bit import BIT
from definit_db.data.field.computer_science.computing import COMPUTING
from definit_db.data.field.computer_science.hardware import HARDWARE
from definit_db.data.field.computer_science.signed_integer import SIGNED_INTEGER
from definit_db.data.field.mathematics.result import RESULT


class _TwosComplement(Definition):
    plain_mentions = ("circuit",)

    def _get_content(self) -> str:
        return f"""
A {BINARY_REPRESENTATION.key.get_reference("binary representation")} method used to represent
{SIGNED_INTEGER.key.get_reference(phrase="signed integers")} in {COMPUTING.key.get_reference(phrase="computing")}. Positive numbers are written in
standard {BINARY_REPRESENTATION.key.get_reference(phrase="binary")} form, while a negative number is represented by inverting all
{BIT.key.get_reference("bits")} of its positive counterpart and adding 1. This lets the same
{HARDWARE.key.get_reference(phrase="hardware")} circuitry perform
arithmetic on both positive and negative values, which is why it is the most common way to represent
{SIGNED_INTEGER.key.get_reference(phrase="signed integers")}.

---

In a 4-{BIT.key.get_reference(phrase="bit")} system, +5 is written as `0101`. To represent -5, invert every
{BIT.key.get_reference(phrase="bit")} of `0101` to get `1010`, then add 1 to obtain `1011`. Reading `1011` as two's
complement gives back -5, while the leftmost {BIT.key.get_reference(phrase="bit")} being 1 signals that the value is
negative. The same addition circuit works for both signs: adding `0101` (+5) and `1011` (-5) yields `0000` with a
discarded carry, confirming the {RESULT.key.get_reference(phrase="result")} is 0.

:::question
In this example, how is -5 represented?
- A) By adding a minus sign
- B) By inverting all {BIT.key.get_reference(phrase="bits")} of its positive counterpart and adding 1
- C) By inverting only the last {BIT.key.get_reference(phrase="bit")}
- D) By adding 5
Correct: B
:::
"""


TWOS_COMPLEMENT = _TwosComplement(
    key=DefinitionKey(
        name="two's complement",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["2's complement"],
)
