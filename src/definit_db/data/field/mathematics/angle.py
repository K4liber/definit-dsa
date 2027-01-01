from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.plane import PLANE
from definit_db.data.field.mathematics.point import POINT


class _Angle(Definition):
    forms = ("angles",)

    plain_mentions = (
        "called",
        "in degrees",
        "measured",
        "vertex",
    )

    def _get_content(self) -> str:
        return f"""
The amount of turn between two lines in a {PLANE.key.get_reference()} that meet at a common {POINT.key.get_reference(phrase="point")}, called the
vertex. An angle is the opening between the two lines, and it does not depend on how long the lines are. Angles
are measured in degrees (°), where a full turn is 360° and a quarter turn is 90°.

---

At 3 o'clock, the hands of a clock form an angle of 90°: the minute hand has turned a quarter of a full turn away
from the hour hand. At 6 o'clock they form an angle of 180°, half a turn.

:::question
At 9 o'clock, the clock hands form an angle of 90°. Which option describes what the angle shows?
- A) The amount of turn between two lines in a {PLANE.key.get_reference(phrase="plane")} that meet at a common {POINT.key.get_reference(phrase="point")}
- B) The length of the longer hand
- C) Only a full turn of 360°
- D) The {POINT.key.get_reference(phrase="point")} where the hands meet
Correct: A
:::
"""


ANGLE = _Angle(
    key=DefinitionKey(
        name="angle",
        field=FieldName.MATHEMATICS,
    ),
)
