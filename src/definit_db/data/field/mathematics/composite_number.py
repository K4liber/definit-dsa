from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.divisor import DIVISOR
from definit_db.data.field.mathematics.integer import INTEGER
from definit_db.data.field.mathematics.prime_number import PRIME_NUMBER


class _CompositeNumber(Definition):
    forms = ("composite numbers",)

    def _get_content(self) -> str:
        return f"""
A positive {INTEGER.key.get_reference("integer")} greater than 1 that is not a
{PRIME_NUMBER.key.get_reference("prime number")} — equivalently, it has at least one positive
{DIVISOR.key.get_reference(phrase="divisor")} other than 1 and itself.

---

4, 6, 8, 9, and 10 are composite numbers — for example, 9 = 3 × 3, so 3 is a
{DIVISOR.key.get_reference(phrase="divisor")} of 9 other than 1 and 9.

2, 3, 5, and 7 are not composite numbers — they are {PRIME_NUMBER.key.get_reference("prime numbers")}.
1 is not composite either, since it has no positive {DIVISOR.key.get_reference(phrase="divisor")} other than itself.

:::question
Which of the following is a composite number: a positive {INTEGER.key.get_reference(phrase="integer")} greater than 1 that is not {PRIME_NUMBER.key.get_reference(phrase="prime")}?
- A) 2
- B) 9
- C) 7
- D) 1
Correct: B
:::
"""


COMPOSITE_NUMBER = _CompositeNumber(
    key=DefinitionKey(
        name="composite number",
        field=FieldName.MATHEMATICS,
    )
)
