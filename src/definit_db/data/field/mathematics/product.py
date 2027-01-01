from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.result import RESULT


class _Product(Definition):
    forms = ("multiplications", "products")

    def _get_content(self) -> str:
        return f"""
The {RESULT.key.get_reference(phrase="result")} of applying the multiplication
{OPERATION.key.get_reference("operation")} to two or more numbers.

---

3 × 4 = 12, so 12 is the product of 3 and 4.
2 × 5 × 3 = 30, so 30 is the product of 2, 5, and 3.

:::question
In this example, what is 12?
- A) A number being multiplied
- B) The {RESULT.key.get_reference(phrase="result")} of applying the multiplication {OPERATION.key.get_reference(phrase="operation")} to 3 and 4: their product
- C) The sum of 3 and 4
- D) An {OBJECT.key.get_reference(phrase="object")} that is multiplied by itself
Correct: B
:::
"""


PRODUCT = _Product(
    key=DefinitionKey(
        name="product",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["multiplication"],
)
