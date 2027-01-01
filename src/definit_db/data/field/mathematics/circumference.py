from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.unit import UNIT


class _Circumference(Definition):
    def _get_content(self) -> str:
        return f"""
The circumference of a circle is the distance once around it.

---

If you walk half the way around a circle and cover 10 {UNIT.key.get_reference(phrase="units")}, the circumference is 20 {UNIT.key.get_reference(phrase="units")}.

:::question
If you walk 3/4 of the way around the same circle, how many {UNIT.key.get_reference(phrase="units")} do you cover?
- A) 15 {UNIT.key.get_reference(phrase="units")}
- B) 20 {UNIT.key.get_reference(phrase="units")}
- C) 25 {UNIT.key.get_reference(phrase="units")}
- D) 30 {UNIT.key.get_reference(phrase="units")}
Correct: A
:::
"""


CIRCUMFERENCE = _Circumference(
    key=DefinitionKey(
        name="circumference",
        field=FieldName.MATHEMATICS,
    ),
)
