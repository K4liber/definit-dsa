from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.angle import ANGLE
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.point import POINT
from definit_db.data.field.mathematics.transformation import TRANSFORMATION


class _Rotation(Definition):
    plain_mentions = ("degrees",)

    def _get_content(self) -> str:
        return f"""
A {TRANSFORMATION.key.get_reference(phrase="transformation")} that turns an 
{OBJECT.key.get_reference(phrase="object")} around a fixed {POINT.key.get_reference(phrase="point")} (the center of rotation) by a given
{ANGLE.key.get_reference(phrase="angle")}, 
keeping the distance from each {POINT.key.get_reference(phrase="point")} to the center unchanged.

---

Rotating the {POINT.key.get_reference(phrase="point")} (1, 0) by 90 degrees counterclockwise around the origin produces the {POINT.key.get_reference(phrase="point")} (0, 1): the
{POINT.key.get_reference(phrase="point")}'s distance from the origin (1) stays the same, but its position turns around the center by the given
{ANGLE.key.get_reference(phrase="angle")}.

:::question
In this example, which {POINT.key.get_reference(phrase="point")} does rotating (1, 0) by 90 degrees counterclockwise produce?
- A) (1, 0)
- B) (-1, 0)
- C) (0, 1)
- D) (0, -1)
Correct: C
:::
"""


ROTATION = _Rotation(
    key=DefinitionKey(
        name="rotation",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["circular shift"],
)
