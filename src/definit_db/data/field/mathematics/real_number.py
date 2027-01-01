from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.integer import INTEGER
from definit_db.data.field.mathematics.pi import PI


class _RealNumber(Definition):
    forms = ("real numbers",)

    def _get_content(self) -> str:
        return f"""
A number that can represent a
quantity on the continuous number line.

---

3, -7, and 0 are real numbers — each is also an {INTEGER.key.get_reference(phrase="integer")}.
0.5 and {PI.key.get_reference(phrase="π")} (≈ 3.14159) are real numbers too, even though neither is an
{INTEGER.key.get_reference(phrase="integer")}.

:::question
Which of the following is a real number but not an {INTEGER.key.get_reference(phrase="integer")}?
- A) -2
- B) 0
- C) 1.25
- D) 4
Correct: C
:::
"""


REAL_NUMBER = _RealNumber(
    key=DefinitionKey(
        name="Real number",
        field=FieldName.MATHEMATICS,
    )
)
