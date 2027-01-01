from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName


class _Point(Definition):
    forms = ("points", "pointing")

    def _get_content(self) -> str:
        return """
A point is an exact position. It has no size or shape.

---

The position where two sides of a sheet of paper meet at a corner is a point.

:::question
What is a point?
- A) A flat shape
- B) A line with a length
- C) A round shape
- D) An exact position: it has no size or shape
Correct: D
:::
"""


POINT = _Point(
    key=DefinitionKey(
        name="point",
        field=FieldName.MATHEMATICS,
    ),
)
