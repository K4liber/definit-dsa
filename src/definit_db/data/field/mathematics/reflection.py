from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.plane import PLANE
from definit_db.data.field.mathematics.point import POINT
from definit_db.data.field.mathematics.transformation import TRANSFORMATION


class _Reflection(Definition):
    forms = (
        "mirror",
        "mirrors",
    )

    def _get_content(self) -> str:
        return f"""
A {TRANSFORMATION.key.get_reference(phrase="transformation")} that produces a
mirror image of an {OBJECT.key.get_reference(phrase="object")} across a line, {POINT.key.get_reference(phrase="point")}, or
{PLANE.key.get_reference(phrase="plane")} (the line, {POINT.key.get_reference(phrase="point")}, or {PLANE.key.get_reference(phrase="plane")} of
reflection), so that each {POINT.key.get_reference(phrase="point")} and its image
are the same distance from the line, {POINT.key.get_reference(phrase="point")}, or {PLANE.key.get_reference(phrase="plane")} but on opposite sides.

---

Reflecting the {POINT.key.get_reference(phrase="point")} (2, 3) across the vertical line x = 0 produces the {POINT.key.get_reference(phrase="point")} (-2, 3): the
x-coordinate is negated while the y-coordinate stays the same, placing the image the same distance from the
line but on the opposite side.

:::question
A {TRANSFORMATION.key.get_reference(phrase="transformation")} produces a mirror image of an {OBJECT.key.get_reference(phrase="object")} across a line. What does reflecting the {POINT.key.get_reference(phrase="point")} (2, 3) across the vertical line x = 0 produce?
- A) (2, -3)
- B) (-2, -3)
- C) (-2, 3)
- D) (3, 2)
Correct: C
:::
"""


REFLECTION = _Reflection(
    key=DefinitionKey(
        name="reflection",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["mirroring"],
)
