from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.additive_inverse import ADDITIVE_INVERSE
from definit_db.data.field.mathematics.natural_number import NATURAL_NUMBER
from definit_db.data.field.mathematics.pi import PI


class _Integer(Definition):
    forms = (
        "integers",
        "whole numbers",
    )

    plain_mentions = (
        "negation",
        "negations",
        "referred",
    )

    def _get_content(self) -> str:
        return f"""
An integer is the number zero (0), a positive
{NATURAL_NUMBER.key.get_reference(phrase="natural number")} (1, 2, 3, ...), or the 
negation of a positive {NATURAL_NUMBER.key.get_reference(phrase="natural number")} (-1, -2, -3, ...). The negations or
{ADDITIVE_INVERSE.key.get_reference(phrase="additive inverses")} of the positive
{NATURAL_NUMBER.key.get_reference(phrase="natural numbers")} are referred to as negative integers.

---

Integers:    ..., -3, -2, -1, 0, 1, 2, 3, ...

Non-integers (not whole numbers):
  0.5, -1.7, 3/4, {PI.key.get_reference(phrase="π")}  — these have fractional parts and are not integers.

:::question
Which of the following is zero, a positive {NATURAL_NUMBER.key.get_reference(phrase="natural number")}, or a negation of one?
- A) 0.5
- B) -3
- C) 3/4
- D) {PI.key.get_reference(phrase="π")}
Correct: B
:::
"""


INTEGER = _Integer(
    key=DefinitionKey(
        name="integer",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["whole number"],
)
