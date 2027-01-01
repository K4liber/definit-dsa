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
If the center is 7 {UNIT.key.get_reference(phrase="units")} from the circle, what is the diameter?
- A) 7 {UNIT.key.get_reference(phrase="units")}
- B) 10.5 {UNIT.key.get_reference(phrase="units")}
- C) 14 {UNIT.key.get_reference(phrase="units")}
- D) 49 {UNIT.key.get_reference(phrase="units")}
Correct: C
:::
"""


DIAMETER = _Diameter(
    key=DefinitionKey(
        name="diameter",
        field=FieldName.MATHEMATICS,
    ),
)
