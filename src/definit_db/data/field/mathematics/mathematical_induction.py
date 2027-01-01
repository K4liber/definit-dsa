from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.base_case import BASE_CASE
from definit_db.data.field.mathematics.natural_number import NATURAL_NUMBER


class _MathematicalInduction(Definition):
    def _get_content(self) -> str:
        return f"""
A proof technique used to show that a statement holds for all 
{NATURAL_NUMBER.key.get_reference("natural numbers")}.

It typically consists of proving a {BASE_CASE.key.get_reference("base case")} and then proving that if the 
statement holds for one value, it also holds for the next.

---

Proving that 1 + 2 + ... + n = n(n+1)/2 for all {NATURAL_NUMBER.key.get_reference("natural numbers")} n:

{BASE_CASE.key.get_reference("Base case")} (n = 1): the sum is 1, and 1(1+1)/2 = 1. ✓

Inductive step: assume the formula holds for some n = k, i.e. 1 + 2 + ... + k = k(k+1)/2.
Then 1 + 2 + ... + k + (k+1) = k(k+1)/2 + (k+1) = (k+1)(k+2)/2. ✓

Since both steps hold, the formula is true for all {NATURAL_NUMBER.key.get_reference(phrase="natural numbers")}.

:::question
A proof checks a statement at `n = 1` and shows that if it holds at `k`, it also holds at `k + 1`. Which option describes what the proof establishes?
- A) Two {NATURAL_NUMBER.key.get_reference(phrase="natural numbers")} only
- B) Only the largest value
- C) The statement for negative numbers
- D) A {BASE_CASE.key.get_reference(phrase="base case")} and that if the statement holds for one value, it also holds for the next
Correct: D
:::
"""


MATHEMATICAL_INDUCTION = _MathematicalInduction(
    key=DefinitionKey(
        name="mathematical induction",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["proof by induction", "induction"],
)
