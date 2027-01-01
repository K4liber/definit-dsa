from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.bound import BOUND
from definit_db.data.field.mathematics.expression import EXPRESSION
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.sine import SINE


class _UpperBound(Definition):
    def _get_content(self) -> str:
        return f"""
A {BOUND.key.get_reference()} that establishes the maximum value or growth rate that a
{FUNCTION.key.get_reference()} or {EXPRESSION.key.get_reference()} can achieve. An upper bound provides a ceiling on
values: they may approach this ceiling but cannot exceed it.

---

For the {FUNCTION.key.get_reference()} f(x) = {SINE.key.get_reference(phrase="sin")}(x), the number 1 is an upper
bound: the
{FUNCTION.key.get_reference(phrase="function")}'s values never rise above it. Any larger value, such as 2, is also an
upper bound, but 1 is the
smallest (tightest) one.

:::question
In this example, why is 1 an upper {BOUND.key.get_reference(phrase="bound")}?
- A) Because the {FUNCTION.key.get_reference(phrase="function")} equals 1 everywhere
- B) Because the {FUNCTION.key.get_reference(phrase="function")}'s values never rise above it
- C) Because 1 is the {INPUT_DATA.key.get_reference(phrase="input")}
- D) Because the {FUNCTION.key.get_reference(phrase="function")} is negative
Correct: B
:::
"""


UPPER_BOUND = _UpperBound(
    key=DefinitionKey(
        name="upper_bound",
        field=FieldName.MATHEMATICS,
    )
)
