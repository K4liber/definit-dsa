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
In this example, what is the circumference?
- A) 5 {UNIT.key.get_reference(phrase="units")}
- B) 10 {UNIT.key.get_reference(phrase="units")}
- C) 20 {UNIT.key.get_reference(phrase="units")}
- D) 40 {UNIT.key.get_reference(phrase="units")}
Correct: C
:::
"""


CIRCUMFERENCE = _Circumference(
    key=DefinitionKey(
        name="circumference",
        field=FieldName.MATHEMATICS,
    ),
)
