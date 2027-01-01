from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.exponent import EXPONENT
from definit_db.data.field.mathematics.integer import INTEGER
from definit_db.data.field.mathematics.product import PRODUCT


class _Exponentiation(Definition):
    forms = ("power", "powers")
    plain_mentions = ("base",)

    def _get_content(self) -> str:
        return f"""
Exponentiation raises a base to an {EXPONENT.key.get_reference(phrase="exponent")}. For a positive
{INTEGER.key.get_reference(phrase="integer")} {EXPONENT.key.get_reference(phrase="exponent")} n, the power `b^n`
is the {PRODUCT.key.get_reference(phrase="product")} of n copies of b.

---

`3^4 = 3 × 3 × 3 × 3 = 81`. For a nonzero base, an {EXPONENT.key.get_reference(phrase="exponent")} of zero gives
1, so `3^0 = 1`.

:::question
Exponentiation raises a base to an {EXPONENT.key.get_reference(phrase="exponent")}. For a positive {INTEGER.key.get_reference(phrase="integer")} {EXPONENT.key.get_reference(phrase="exponent")} n, what is b^n?
- A) b multiplied by n
- B) b plus n
- C) The {PRODUCT.key.get_reference(phrase="product")} of n copies of b
- D) b divided by n
Correct: C
:::
"""


EXPONENTIATION = _Exponentiation(
    key=DefinitionKey(name="exponentiation", field=FieldName.MATHEMATICS),
)
