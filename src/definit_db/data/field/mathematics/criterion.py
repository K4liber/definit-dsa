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
To decide whether a number is odd, which criterion should be used?
- A) Whether it is {DIVISOR.key.get_reference(phrase="divisible")} by 2
- B) Whether it is not {DIVISOR.key.get_reference(phrase="divisible")} by 2
- C) Whether it is greater than 2
- D) Whether it equals 2
Correct: B
:::
"""


CRITERION = _Criterion(
    key=DefinitionKey(
        name="criterion",
        field=FieldName.MATHEMATICS,
    )
)
