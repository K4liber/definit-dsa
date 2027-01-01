from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.integer import INTEGER
from definit_db.data.field.mathematics.product import PRODUCT


class _Factorial(Definition):
    forms = ("factorials",)

    def _get_content(self) -> str:
        return f"""
The factorial of a non-negative {INTEGER.key.get_reference("integer")} n, written n!, is the
{PRODUCT.key.get_reference("product")} of all positive {INTEGER.key.get_reference(phrase="integers")} up to n.

By convention, 0! = 1.

---

5! = 5 × 4 × 3 × 2 × 1 = 120

3! = 3 × 2 × 1 = 6

0! = 1  (by convention)

:::question
What is 5!: the {PRODUCT.key.get_reference(phrase="product")} of all positive {INTEGER.key.get_reference(phrase="integers")} up to 5?
- A) 25
- B) 15
- C) 120
- D) 60
Correct: C
:::
"""


FACTORIAL = _Factorial(
    key=DefinitionKey(
        name="factorial",
        field=FieldName.MATHEMATICS,
    )
)
