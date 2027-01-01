from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.angle import ANGLE
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.perpendicular import PERPENDICULAR
from definit_db.data.field.mathematics.product import PRODUCT
from definit_db.data.field.mathematics.vector import VECTOR


class _Cosine(Definition):
    plain_mentions = ("point",)

    def _get_content(self) -> str:
        return f"""
Cosine is a {FUNCTION.key.get_reference()} that assigns to each {ANGLE.key.get_reference()} a
number between -1 and 1, which tells how much the two sides of the
{ANGLE.key.get_reference()} point in the same direction. The cosine is 1 when they point the same way, 0 when they
are {PERPENDICULAR.key.get_reference()}, and -1 when they point in opposite directions. For two
{VECTOR.key.get_reference(phrase="vectors")}, the cosine of the {ANGLE.key.get_reference()} between them equals the
sum of the {PRODUCT.key.get_reference(phrase="products")} of their corresponding values, divided by the
{PRODUCT.key.get_reference()} of their lengths.

---

For the {VECTOR.key.get_reference(phrase="vectors")} (1, 0) and (0, 1) the {ANGLE.key.get_reference()} between them
is 90° and the cosine is 0. For (1, 0) and (2, 0) the {ANGLE.key.get_reference()} is 0° and the cosine is 1: the sum
of {PRODUCT.key.get_reference(phrase="products")} is 1×2 + 0×0 = 2, the {PRODUCT.key.get_reference()} of the
lengths is 1 × 2 = 2, and 2 / 2 = 1.

:::question
In this example, when is the cosine 0?
- A) When the two sides point in the same direction
- B) When they are {PERPENDICULAR.key.get_reference(phrase="perpendicular")}
- C) When they point in opposite directions
- D) When the {ANGLE.key.get_reference(phrase="angle")} is 0
Correct: B
:::
"""


COSINE = _Cosine(
    key=DefinitionKey(
        name="cosine",
        field=FieldName.MATHEMATICS,
    ),
)
