from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.binary_representation import BINARY_REPRESENTATION
from definit_db.data.field.computer_science.bit import BIT
from definit_db.data.field.computer_science.bitwise_operation import BITWISE_OPERATION
from definit_db.data.field.mathematics.integer import INTEGER


class _RightShift(Definition):
    forms = ("right shifts",)

    plain_mentions = (
        "Shifting",
        "shifts",
    )

    def _get_content(self) -> str:
        return f"""
A {BITWISE_OPERATION.key.get_reference("bitwise operation")} 
that shifts all {BIT.key.get_reference("bits")} in a 
{BINARY_REPRESENTATION.key.get_reference("binary representation")} to the right by a 
specified number of positions. For non-negative {INTEGER.key.get_reference(phrase="integer")} values, right shift
by one position is equivalent to {INTEGER.key.get_reference()} division by 2.

---

Shifting the 8-{BIT.key.get_reference(phrase="bit")} value 11001100 (204) right by two positions yields 00110011 (51),
which is exactly 204 // 4. The two rightmost {BIT.key.get_reference(phrase="bits")} are discarded; what fills the
vacated positions on the left depends on which variant of
right shift is used.

:::question
Shifting the 8-{BIT.key.get_reference(phrase="bit")} value 11001100 (204) right by one position yields which decimal value?
- A) 51
- B) 102
- C) 204
- D) 25
Correct: B
:::
"""


RIGHT_SHIFT = _RightShift(DefinitionKey(name="right shift", field=FieldName.COMPUTER_SCIENCE))
