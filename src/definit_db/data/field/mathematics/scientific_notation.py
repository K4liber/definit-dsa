from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.coefficient import COEFFICIENT
from definit_db.data.field.mathematics.digit import DIGIT
from definit_db.data.field.mathematics.exponent import EXPONENT
from definit_db.data.field.mathematics.exponentiation import EXPONENTIATION
from definit_db.data.field.mathematics.integer import INTEGER
from definit_db.data.field.mathematics.product import PRODUCT
from definit_db.data.field.mathematics.real_number import REAL_NUMBER


class _ScientificNotation(Definition):
    plain_mentions = ("sets",)

    def _get_content(self) -> str:
        return f"""
A way of writing a {REAL_NUMBER.key.get_reference(phrase="real number")} as the
{PRODUCT.key.get_reference(phrase="product")} of a
{COEFFICIENT.key.get_reference()} and a {EXPONENTIATION.key.get_reference(phrase="power")} of ten: a × 10^n, where
the {COEFFICIENT.key.get_reference()} a
satisfies 1 ≤ |a| < 10 and the {EXPONENT.key.get_reference()} n is an {INTEGER.key.get_reference(phrase="integer")}.
The {EXPONENT.key.get_reference()} sets the magnitude of the number, while the
{COEFFICIENT.key.get_reference()} carries its significant {DIGIT.key.get_reference(phrase="digits")}.

---

The number 602200000000000000000000 is written in scientific notation
as 6.022 × 10^23: the {COEFFICIENT.key.get_reference()} is 6.022 (significant
{DIGIT.key.get_reference(phrase="digits")}) and the {EXPONENT.key.get_reference()} 23 sets the magnitude.
Likewise, 0.00032 is written as 3.2 × 10^-4, where the negative {EXPONENT.key.get_reference()} indicates a small
magnitude.

:::question
Scientific notation writes a {REAL_NUMBER.key.get_reference(phrase="real number")} as the {PRODUCT.key.get_reference(phrase="product")} of a {COEFFICIENT.key.get_reference(phrase="coefficient")} and a {EXPONENTIATION.key.get_reference(phrase="power")} of ten, with 1 ≤ |a| < 10. How is 602200000000000000000000 written?
- A) 6.022 × 10^22
- B) 60.22 × 10^23
- C) 6.022 × 10^23
- D) 6.022 × 23
Correct: C
:::
"""


SCIENTIFIC_NOTATION = _ScientificNotation(
    key=DefinitionKey(
        name="scientific notation",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["standard form"],
)
