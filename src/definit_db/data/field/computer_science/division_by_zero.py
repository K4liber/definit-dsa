from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.assertion import ASSERTION
from definit_db.data.field.computer_science.bug import BUG
from definit_db.data.field.computer_science.operation import OPERATION
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.variable import VARIABLE
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.condition import CONDITION
from definit_db.data.field.mathematics.divisor import DIVISOR
from definit_db.data.field.mathematics.numeral_system import NUMERAL_SYSTEM
from definit_db.data.field.mathematics.result import RESULT


class _DivisionByZero(Definition):
    def _get_content(self) -> str:
        return f"""
A {BUG.key.get_reference(phrase="error")} that occurs when a division {OPERATION.key.get_reference(phrase="operation")} 
is attempted with a {DIVISOR.key.get_reference(phrase="divisor")} of zero. Since division by zero is undefined in
standard arithmetic, the {RESULT.key.get_reference(phrase="result")} cannot be 
{COMPUTATION.key.get_reference(phrase="computed")}, and the {NUMERAL_SYSTEM.key.get_reference(phrase="number system")} 
has no valid value for it.

---

A {PROGRAM.key.get_reference(phrase="program")} that divides 100 by a
{VARIABLE.key.get_reference(phrase="variable")} `count` will trigger a division-by-zero
{BUG.key.get_reference(phrase="error")} when `count` is 0. Without protection, the
{PROGRAM.key.get_reference(phrase="program")} crashes at that line; with a guard such as an
{ASSERTION.key.get_reference(phrase="assertion")} or a {CONDITION.key.get_reference(phrase="conditional")}
check, the {BUG.key.get_reference(phrase="error")} can be caught and handled gracefully instead.

:::question
In this example, why does dividing 100 by `count` trigger an error when `count` is 0?
- A) Because 100 is too large
- B) Because division by zero is undefined: the {RESULT.key.get_reference(phrase="result")} cannot be {COMPUTATION.key.get_reference(phrase="computed")}
- C) Because count is negative
- D) Because the {PROGRAM.key.get_reference(phrase="program")} is too long
Correct: B
:::
"""


DIVISION_BY_ZERO = _DivisionByZero(
    key=DefinitionKey(
        name="division by zero",
        field=FieldName.COMPUTER_SCIENCE,
    )
)
