from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.expression import EXPRESSION
from definit_db.data.field.mathematics.product import PRODUCT


class _Factor(Definition):
    forms = ("factors",)

    def _get_content(self) -> str:
        return f"""
A factor is one of the numbers or {EXPRESSION.key.get_reference("expressions")} multiplied
together to form a {PRODUCT.key.get_reference()}.

---

In 3 × 4 = 12, the factors are 3 and 4, and the {PRODUCT.key.get_reference()} is 12.
In 2 × (x + 1), the factors are 2 and the entire {EXPRESSION.key.get_reference()} (x + 1).

:::question
In 5 × (x - 2), what are the factors: the numbers or {EXPRESSION.key.get_reference(phrase="expressions")} multiplied together to form a {PRODUCT.key.get_reference(phrase="product")}?
- A) 5 and x
- B) 5 and the entire {EXPRESSION.key.get_reference(phrase="expression")} (x - 2)
- C) x and -2
- D) The {PRODUCT.key.get_reference(phrase="product")} only
Correct: B
:::
"""


FACTOR = _Factor(
    key=DefinitionKey(
        name="factor",
        field=FieldName.MATHEMATICS,
    ),
)
