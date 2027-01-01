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
Two sides meet at a corner. Does that corner have size or shape?
- A) Yes, it has size
- B) No, it is an exact position without size or shape
- C) Yes, it has shape
- D) Yes, it has both size and shape
Correct: B
:::
"""


POINT = _Point(
    key=DefinitionKey(
        name="point",
        field=FieldName.MATHEMATICS,
    ),
)
