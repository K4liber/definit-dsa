from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.computation.computation import COMPUTATION
from definit_db.data.field.mathematics.definitions.fundamental.combination import COMBINATION
from definit_db.data.field.mathematics.definitions.fundamental.factorial import FACTORIAL
from definit_db.data.field.mathematics.definitions.fundamental.item import ITEM
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.order import ORDER


class _BinomialCoefficient(Definition):
    forms = ("combinations",)

    def _get_content(self) -> str:
        return f"""
A {NUMBER.key.get_reference()} that counts how many ways to choose k {ITEM.key.get_reference("items")} 
from n {ITEM.key.get_reference("items")}, ignoring {ORDER.key.get_reference(phrase="order")}.

It is closely related to {COMBINATION.key.get_reference("combinations")} and is commonly written as "n choose k".

Given the {FACTORIAL.key.get_reference("factorials")} of n, k, and n-k, it is {COMPUTATION.key.get_reference(phrase="computed")} as:

  n choose k = n! / (k! × (n-k)!)

---

Choosing 2 {ITEM.key.get_reference("items")} from 5 has "10" possible {COMBINATION.key.get_reference("combinations")}. 
This count, written "5 choose 2", is the binomial coefficient for "n = 5" and "k = 2", 
{COMPUTATION.key.get_reference(phrase="computed")} as 5! / (2! × 3!) = 120 / (2 × 6) = "10".
"""


BINOMIAL_COEFFICIENT = _BinomialCoefficient(
    key=DefinitionKey(
        name="binomial coefficient",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("n choose k", "combination"),
)
