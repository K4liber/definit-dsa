from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.point import POINT
from definit_db.data.field.mathematics.set import SET


class _Space(Definition):
    forms = ("spaces",)

    def _get_content(self) -> str:
        return f"""
A space is a {SET.key.get_reference(phrase="set")} of {POINT.key.get_reference(phrase="points")}
with rules that describe how those {POINT.key.get_reference(phrase="points")} relate to one another.

---

A space can have just one {POINT.key.get_reference(phrase="point")}, with a rule that the distance
from that {POINT.key.get_reference(phrase="point")} to itself is zero.

:::question
A {SET.key.get_reference(phrase="set")} of {POINT.key.get_reference(phrase="points")} has a rule defining distance between any two. What does the rule describe?
- A) How the {POINT.key.get_reference(phrase="points")} relate to one another
- B) A single value
- C) A single number
- D) A circle
Correct: A
:::
"""


SPACE = _Space(
    key=DefinitionKey(
        name="space",
        field=FieldName.MATHEMATICS,
    ),
)
