from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.product import PRODUCT


class _Reciprocal(Definition):
    def _get_content(self) -> str:
        return f"""
The reciprocal of a number is 1 divided by that number:
the reciprocal of x is 1/x. The
{PRODUCT.key.get_reference()} of a number and its reciprocal is 1, and 0 has no
reciprocal, because dividing by 0 is
not defined.

---

The reciprocal of 4 is 1/4 = 0.25, and 4 × 0.25 = 1. The reciprocal of 1/2 is 2, and the reciprocal of -5 is -0.2.

:::question
What is the {PRODUCT.key.get_reference(phrase="product")} of a number and its reciprocal?
- A) 0
- B) The number itself
- C) 1
- D) It is always undefined
Correct: C
:::
"""


RECIPROCAL = _Reciprocal(
    key=DefinitionKey(
        name="reciprocal",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("multiplicative inverse",),
)
