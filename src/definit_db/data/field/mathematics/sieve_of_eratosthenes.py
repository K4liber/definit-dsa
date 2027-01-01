from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.bound import BOUND
from definit_db.data.field.mathematics.composite_number import COMPOSITE_NUMBER
from definit_db.data.field.mathematics.divisor import DIVISOR
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.iteration import ITERATION
from definit_db.data.field.mathematics.natural_number import NATURAL_NUMBER
from definit_db.data.field.mathematics.prime_number import PRIME_NUMBER
from definit_db.data.field.mathematics.square import SQUARE
from definit_db.data.field.mathematics.square_root import SQUARE_ROOT


class _SieveOfEratosthenes(Definition):
    def _get_content(self) -> str:
        return f"""
An {ALGORITHM.key.get_reference()} that finds all
{PRIME_NUMBER.key.get_reference(phrase="prime numbers")} up to a given {BOUND.key.get_reference()} n.

It works by {ITERATION.key.get_reference(phrase="iteratively")} marking multiples of each
{PRIME_NUMBER.key.get_reference(phrase="prime")} starting from 2; any unmarked
number remaining is
{PRIME_NUMBER.key.get_reference(phrase="prime")}. Marking can stop as soon as the next unmarked
number's
{SQUARE.key.get_reference()} exceeds n, since any {COMPOSITE_NUMBER.key.get_reference(phrase="composite number")} up to
n must be {DIVISOR.key.get_reference(phrase="divisible")} by a {PRIME_NUMBER.key.get_reference(phrase="prime number")} no greater than its
own {SQUARE_ROOT.key.get_reference(phrase="square root")}.

The {INPUT_DATA.key.get_reference(phrase="input")} {BOUND.key.get_reference(phrase="bound")} n is typically a 
{NATURAL_NUMBER.key.get_reference(phrase="natural number")}.

---

To find all {PRIME_NUMBER.key.get_reference(phrase="primes")} up to n = 30: start with the
numbers 2 through 30, then
cross out every multiple of 2 (4, 6, 8, ...), every remaining multiple of 3 (9, 15, 21, ...), and every remaining
multiple of 5 (25). Since 7 × 7 = 49 exceeds 30, no further marking is needed. The
numbers that are never crossed
out — 2, 3, 5, 7, 11, 13, 17, 19, 23, and 29 — are exactly the {PRIME_NUMBER.key.get_reference(phrase="prime numbers")}
up to 30.

:::question
How does the sieve of Eratosthenes find all {PRIME_NUMBER.key.get_reference(phrase="prime numbers")} up to a {BOUND.key.get_reference(phrase="bound")} n?
- A) By checking every number against all smaller numbers
- B) By writing numbers without looking
- C) By finding {SQUARE_ROOT.key.get_reference(phrase="square roots")} for every number
- D) By {ITERATION.key.get_reference(phrase="iteratively")} marking multiples of each {PRIME_NUMBER.key.get_reference(phrase="prime")} starting from 2; any unmarked number remaining is {PRIME_NUMBER.key.get_reference(phrase="prime")}
Correct: D
:::
"""


SIEVE_OF_ERATOSTHENES = _SieveOfEratosthenes(
    key=DefinitionKey(
        name="Sieve of Eratosthenes",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["sieve", "prime sieve"],
)
