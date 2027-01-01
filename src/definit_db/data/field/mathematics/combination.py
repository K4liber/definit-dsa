from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.set import SET


class _Combination(Definition):
    forms = ("combinations",)

    def _get_content(self) -> str:
        return f"""
A way of selecting {OBJECT.key.get_reference("objects")} from a 
{SET.key.get_reference("set")} where the {ORDER.key.get_reference(phrase="order")} of selection does not matter.

---

Choosing 2 fruits from the {SET.key.get_reference("set")} {{apple, banana, cherry}} gives three 
combinations: {{apple, banana}}, {{apple, cherry}}, and {{banana, cherry}}. Picking 
banana then apple is the same combination as picking apple then banana, since
{ORDER.key.get_reference(phrase="order")} 
does not matter.

:::question
In this example, why is picking banana then apple the same selection as picking apple then banana?
- A) Because the {ORDER.key.get_reference(phrase="order")} of selection does not matter for a combination
- B) Because the fruits are equal
- C) Because the {SET.key.get_reference(phrase="set")} is empty
- D) Because {ORDER.key.get_reference(phrase="order")} always matters
Correct: A
:::
"""


COMBINATION = _Combination(
    key=DefinitionKey(
        name="combination",
        field=FieldName.MATHEMATICS,
    )
)
