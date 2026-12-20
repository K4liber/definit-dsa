from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.coefficient import COEFFICIENT
from definit_db.data.field.mathematics.definitions.fundamental.digit import DIGIT
from definit_db.data.field.mathematics.definitions.fundamental.exponent import EXPONENT
from definit_db.data.field.mathematics.definitions.fundamental.integer import INTEGER
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.product import PRODUCT
from definit_db.data.field.mathematics.definitions.fundamental.real_number import REAL_NUMBER


class _ScientificNotation(Definition):
    plain_mentions = ("sets",)

    def _get_content(self) -> str:
        return f"""
A way of writing a {REAL_NUMBER.key.get_reference(phrase="real number")} as the
{PRODUCT.key.get_reference(phrase="product")} of a
{COEFFICIENT.key.get_reference()} and a power of ten: a × 10^n, where the {COEFFICIENT.key.get_reference()} a
satisfies 1 ≤ |a| < 10 and the {EXPONENT.key.get_reference()} n is an {INTEGER.key.get_reference(phrase="integer")}.
The {EXPONENT.key.get_reference()} sets the magnitude of the {NUMBER.key.get_reference(phrase="number")}, while the
{COEFFICIENT.key.get_reference()} carries its significant {DIGIT.key.get_reference(phrase="digits")}.

---

The {NUMBER.key.get_reference(phrase="number")} 602200000000000000000000 is written in scientific notation
as 6.022 × 10^23: the {COEFFICIENT.key.get_reference()} is 6.022 (significant
{DIGIT.key.get_reference(phrase="digits")}) and the {EXPONENT.key.get_reference()} 23 sets the magnitude.
Likewise, 0.00032 is written as 3.2 × 10^-4, where the negative {EXPONENT.key.get_reference()} indicates a small
magnitude.
"""


SCIENTIFIC_NOTATION = _ScientificNotation(
    key=DefinitionKey(
        name="scientific notation",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["standard form"],
)
