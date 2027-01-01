from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.integer import INTEGER
from definit_db.data.field.mathematics.square_root import SQUARE_ROOT


class _PerfectSquare(Definition):
    def _get_content(self) -> str:
        return f"""
A non-negative {INTEGER.key.get_reference("integer")} that can be written as n² for
some {INTEGER.key.get_reference(phrase="integer")} n.

Equivalently, x is a perfect square if the {SQUARE_ROOT.key.get_reference(phrase="square root")} of x is an
{INTEGER.key.get_reference(phrase="integer")}.

---

9 is a perfect square because 9 = 3², and the {SQUARE_ROOT.key.get_reference(phrase="square root")} of 9
is 3 — an {INTEGER.key.get_reference("integer")}.

8 is not a perfect square because the {SQUARE_ROOT.key.get_reference(phrase="square root")} of 8 ≈ 2.83,
which is not an {INTEGER.key.get_reference("integer")}.

:::question
In this example, which number is a perfect square?
- A) 8
- B) 9
- C) 2
- D) 10
Correct: B
:::
"""


PERFECT_SQUARE = _PerfectSquare(
    key=DefinitionKey(
        name="perfect square",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["square number"],
)
