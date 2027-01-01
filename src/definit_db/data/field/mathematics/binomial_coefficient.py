from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.binomial import BINOMIAL
from definit_db.data.field.mathematics.coefficient import COEFFICIENT
from definit_db.data.field.mathematics.combination import COMBINATION
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.factor import FACTOR
from definit_db.data.field.mathematics.factorial import FACTORIAL
from definit_db.data.field.mathematics.integer import INTEGER
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.order import ORDER


class _BinomialCoefficient(Definition):
    forms = ("combinations",)

    def _get_content(self) -> str:
        return f"""
A number that counts how many ways to choose k {ITEM.key.get_reference(phrase="items")}
from n {ITEM.key.get_reference(phrase="items")}, ignoring {ORDER.key.get_reference(phrase="order")}.

This number is written as "n choose k". It is also the {COEFFICIENT.key.get_reference(phrase="coefficient")}
of `a^(n-k)b^k` when `(a + b)^n` is expanded: choose which k of the n
{FACTOR.key.get_reference(phrase="factors")} to take `b` from. Take `a` from the others.

For {INTEGER.key.get_reference(phrase="integers")} `0 <= k <= n`, it is {COMPUTATION.key.get_reference(phrase="computed")} using
{FACTORIAL.key.get_reference(phrase="factorials")}:

  n choose k = n! / (k! × (n-k)!)

---

Choosing 2 {ITEM.key.get_reference(phrase="items")} from 5 gives 10 possible
{COMBINATION.key.get_reference(phrase="combinations")}: 5 choose 2 = 5! / (2! × 3!) = 10.

In `(a + b)^5`, there are five copies of the {BINOMIAL.key.get_reference(phrase="binomial")} `a + b`.
Taking `b` from two copies and `a` from the other three gives `a³b²`.
There are 10 ways to do this, so together they give `10a³b²`.

:::question
The binomial coefficient counts how many ways to choose k {ITEM.key.get_reference(phrase="items")} from n, {COMPUTATION.key.get_reference(phrase="computed")} with {FACTORIAL.key.get_reference(phrase="factorials")} as n! / (k! × (n-k)!). How many ways are there to choose 2 {ITEM.key.get_reference(phrase="items")} from 5, ignoring {ORDER.key.get_reference(phrase="order")}?
- A) 5
- B) 20
- C) 25
- D) 10
Correct: D
:::
"""


BINOMIAL_COEFFICIENT = _BinomialCoefficient(
    key=DefinitionKey(
        name="binomial coefficient",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("n choose k", "combination"),
)
