from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.product import PRODUCT


class _Exponent(Definition):
    def _get_content(self) -> str:
        return f"""
An exponent is the {NUMBER.key.get_reference()} that says how many times a base is used as a factor in a
{PRODUCT.key.get_reference()}. It is written above and to the right of the base: in b^n the exponent is n and the
base is b, so 10^3 = 10 × 10 × 10. A negative exponent means that the base is divided instead of multiplied:
10^-2 = 1 / (10 × 10).

---

In 2^5 the exponent is 5 and the base is 2: the base is used as a factor five times, 2 × 2 × 2 × 2 × 2 = 32.
In 10^-3 the exponent is -3: 1 / (10 × 10 × 10) = 0.001. In 5^0 the exponent is 0, and the result is 1.
"""


EXPONENT = _Exponent(
    key=DefinitionKey(
        name="exponent",
        field=FieldName.MATHEMATICS,
    ),
)
