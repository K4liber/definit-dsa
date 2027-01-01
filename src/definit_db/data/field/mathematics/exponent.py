from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.factor import FACTOR
from definit_db.data.field.mathematics.product import PRODUCT
from definit_db.data.field.mathematics.reciprocal import RECIPROCAL
from definit_db.data.field.mathematics.result import RESULT


class _Exponent(Definition):
    plain_mentions = ("base",)

    def _get_content(self) -> str:
        return f"""
An exponent is the number that says how many times a base is used as a {FACTOR.key.get_reference()} in a
{PRODUCT.key.get_reference()}. It is written above and to the right of the base: in b^n the exponent is n and the
base is b, so 10^3 = 10 × 10 × 10. A negative exponent indicates taking the
{RECIPROCAL.key.get_reference()} of the base raised to the positive exponent: 10^-2 = 1 / (10 × 10).

---

In 2^5 the exponent is 5 and the base is 2: the base is used as a {FACTOR.key.get_reference()}
five times, 2 × 2 × 2 × 2 × 2 = 32.
In 10^-3 the exponent is -3: 1 / (10 × 10 × 10) = 0.001. In 5^0 the exponent is 0, and the
{RESULT.key.get_reference(phrase="result")} is 1.

:::question
In this example, what does the exponent 5 in 2^5 say?
- A) That the {RESULT.key.get_reference(phrase="result")} is 5
- B) That the base 2 is used as a {FACTOR.key.get_reference(phrase="factor")} five times in the {PRODUCT.key.get_reference(phrase="product")}: 2 × 2 × 2 × 2 × 2 = 32
- C) That 2 is divided by 5
- D) That the base is 5
Correct: B
:::
"""


EXPONENT = _Exponent(
    key=DefinitionKey(
        name="exponent",
        field=FieldName.MATHEMATICS,
    ),
)
