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
Which number is prime?
- A) 9
- B) 15
- C) 17
- D) 21
Correct: C
:::
"""


PRIME_NUMBER = _PrimeNumber(
    key=DefinitionKey(
        name="prime number",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["prime"],
)
