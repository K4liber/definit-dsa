from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.divisor import DIVISOR
from definit_db.data.field.mathematics.integer import INTEGER


class _PrimeNumber(Definition):
    forms = ("prime numbers", "primes")

    def _get_content(self) -> str:
        return f"""
A positive {INTEGER.key.get_reference("integer")} greater than 1 that has
exactly two positive {DIVISOR.key.get_reference(phrase="divisors")}: 1 and itself.

---

2, 3, 5, 7, and 11 are prime numbers — each is only {DIVISOR.key.get_reference(phrase="divisible")} by 1 and itself.

4 is not a prime number because it has three {DIVISOR.key.get_reference(phrase="divisors")}: 1, 2, and 4.
1 is not a prime number because it has only one {DIVISOR.key.get_reference(phrase="divisor")}, not two.

:::question
A prime number is a positive {INTEGER.key.get_reference(phrase="integer")} greater than 1 with exactly two positive {DIVISOR.key.get_reference(phrase="divisors")}. Why is 4 not prime?
- A) Because it is even
- B) Because it has three {DIVISOR.key.get_reference(phrase="divisors")}: 1, 2, and 4
- C) Because it is greater than 1
- D) Because it has no {DIVISOR.key.get_reference(phrase="divisors")}
Correct: B
:::
"""


PRIME_NUMBER = _PrimeNumber(
    key=DefinitionKey(
        name="prime number",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["prime"],
)
