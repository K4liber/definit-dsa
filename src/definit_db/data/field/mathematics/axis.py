from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.perpendicular import PERPENDICULAR
from definit_db.data.field.mathematics.plane import PLANE
from definit_db.data.field.mathematics.point import POINT
from definit_db.data.field.mathematics.reflection import REFLECTION
from definit_db.data.field.mathematics.space import SPACE
from definit_db.data.field.mathematics.transformation import TRANSFORMATION
from definit_db.data.field.mathematics.unit import UNIT


class _Axis(Definition):
    forms = ("axes",)

    plain_mentions = (
        "measured",
        "measuring",
        "reference",
    )

    def _get_content(self) -> str:
        return f"""
An axis is a reference line about which a geometric or coordinate {SPACE.key.get_reference(phrase="space")}
is organized. Positions may be measured
along an axis (as coordinates are along the x-axis and y-axis of a {PLANE.key.get_reference()}), and
{TRANSFORMATION.key.get_reference(phrase="transformations")} may be defined with respect to an axis (as a
{REFLECTION.key.get_reference(phrase="reflection")} {REFLECTION.key.get_reference(phrase="mirrors")} {POINT.key.get_reference(phrase="points")} across it). An axis is itself an
{OBJECT.key.get_reference(phrase="object")} of the {SPACE.key.get_reference(phrase="space")}.

---

In the two-dimensional {PLANE.key.get_reference(phrase="plane")}, the x-axis and y-axis are two
{PERPENDICULAR.key.get_reference(phrase="perpendicular")} reference
lines. The {POINT.key.get_reference(phrase="point")} (3, 5) is located three {UNIT.key.get_reference(phrase="units")} along the x-axis and five {UNIT.key.get_reference(phrase="units")} along the y-axis. Reflecting that {POINT.key.get_reference(phrase="point")}
across the x-axis gives (3, -5): the axis serves both as a basis for measuring position and as the line of
{REFLECTION.key.get_reference(phrase="reflection")}.

:::question
In this example, what are the x-axis and y-axis?
- A) Two horizontal lines
- B) Two {POINT.key.get_reference(phrase="points")}
- C) Two {PERPENDICULAR.key.get_reference(phrase="perpendicular")} reference lines used to describe positions
- D) Two circles
Correct: C
:::
"""


AXIS = _Axis(
    key=DefinitionKey(
        name="axis",
        field=FieldName.MATHEMATICS,
    )
)
