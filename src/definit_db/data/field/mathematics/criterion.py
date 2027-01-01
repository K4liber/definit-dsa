from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.divisor import DIVISOR


class _Criterion(Definition):
    forms = ("criteria",)

    def _get_content(self) -> str:
        return f"""
A standard or principle by which something is judged or decided.

---

To decide whether a number is even, the criterion is whether it is
{DIVISOR.key.get_reference(phrase="divisible")} by 2: 4 satisfies this criterion, while 7 does not.

:::question
In this example, what is the standard by which evenness is judged?
- A) A number that divides another
- B) A proof of a statement
- C) A criterion
- D) A guess
Correct: C
:::
"""


CRITERION = _Criterion(
    key=DefinitionKey(
        name="criterion",
        field=FieldName.MATHEMATICS,
    )
)
