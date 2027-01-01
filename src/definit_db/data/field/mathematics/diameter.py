from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.unit import UNIT


class _Diameter(Definition):
    def _get_content(self) -> str:
        return f"""
The diameter of a circle is the distance straight across it through its center.

---

If the center is 5 {UNIT.key.get_reference(phrase="units")} from the circle, the diameter is 5 + 5 = 10 {UNIT.key.get_reference(phrase="units")}.

:::question
In this example, what is the diameter?
- A) 5 {UNIT.key.get_reference(phrase="units")}
- B) 10 {UNIT.key.get_reference(phrase="units")}
- C) 2.5 {UNIT.key.get_reference(phrase="units")}
- D) 25 {UNIT.key.get_reference(phrase="units")}
Correct: B
:::
"""


DIAMETER = _Diameter(
    key=DefinitionKey(
        name="diameter",
        field=FieldName.MATHEMATICS,
    ),
)
