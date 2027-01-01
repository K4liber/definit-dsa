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
Choosing 2 numbers from the {SET.key.get_reference(phrase="set")} {{1, 2, 3, 4}}, how many combinations are there?
- A) 6
- B) 4
- C) 8
- D) 12
Correct: A
:::
"""


COMBINATION = _Combination(
    key=DefinitionKey(
        name="combination",
        field=FieldName.MATHEMATICS,
    )
)
