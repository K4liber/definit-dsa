from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.factor import FACTOR
from definit_db.data.field.mathematics.integer import INTEGER


class _Divisor(Definition):
    forms = (
        "divisors",
        "divisible",
    )

    plain_mentions = ("leaves",)

    def _get_content(self) -> str:
        return f"""
A divisor of a non-zero {INTEGER.key.get_reference(phrase="integer")} n is an
{INTEGER.key.get_reference(phrase="integer")} d such that n = d × k for some
{INTEGER.key.get_reference(phrase="integer")} k. Equivalently, d divides n (written d | n), or n is divisible by d:
dividing n by d leaves no
remainder.

In n = d × k, both d and k are {INTEGER.key.get_reference("integer")}
{FACTOR.key.get_reference("factors")} of n.

---

The divisors of 12 are 1, 2, 3, 4, 6, and 12, since 12 = 1×12 = 2×6 = 3×4. Each divides 12 with no remainder.
By contrast, 5 is not a divisor of 12: 12 ÷ 5 leaves remainder 2, so 5 does not divide 12.

A divisor of 7 is 1 (since 7 = 1 × 7), and 7 itself is also a divisor (since 7 = 7 × 1).

:::question
A divisor of a non-zero {INTEGER.key.get_reference(phrase="integer")} n is an {INTEGER.key.get_reference(phrase="integer")} d with n = d × k for some {INTEGER.key.get_reference(phrase="integer")} k. Which of the following divides 12 with no remainder?
- A) 5
- B) 4
- C) 7
- D) 8
Correct: B
:::
"""


DIVISOR = _Divisor(
    key=DefinitionKey(
        name="divisor",
        field=FieldName.MATHEMATICS,
    ),
)
