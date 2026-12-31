from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.axis import AXIS
from definit_db.data.field.mathematics.definitions.fundamental.order import ORDER
from definit_db.data.field.mathematics.definitions.fundamental.partitioning import PARTITIONING
from definit_db.data.field.mathematics.definitions.fundamental.perpendicular import PERPENDICULAR
from definit_db.data.field.mathematics.definitions.fundamental.plane import PLANE
from definit_db.data.field.mathematics.definitions.fundamental.point import POINT
from definit_db.data.field.mathematics.definitions.fundamental.unit import UNIT


class _CartesianPlane(Definition):
    plain_mentions = (
        "signed",
        "called",
        "combination",
    )

    def _get_content(self) -> str:
        return f"""
A {PLANE.key.get_reference()} organized by two {PERPENDICULAR.key.get_reference(phrase="perpendicular")}
{AXIS.key.get_reference(phrase="axes")} — conventionally a
horizontal x-{AXIS.key.get_reference(phrase="axis")} and a vertical y-{AXIS.key.get_reference(phrase="axis")}
intersecting at a common origin. Each {POINT.key.get_reference(phrase="point")} in the {PLANE.key.get_reference(phrase="plane")} is identified by an {ORDER.key.get_reference(phrase="ordered")}
pair of numbers called coordinates, which give its signed distance from each
{AXIS.key.get_reference(phrase="axis")}.

---

In the Cartesian plane, the {POINT.key.get_reference(phrase="point")} (3, 5) is located three {UNIT.key.get_reference(phrase="units")} along the x-{AXIS.key.get_reference(phrase="axis")} and
five {UNIT.key.get_reference(phrase="units")} along the y-{AXIS.key.get_reference(phrase="axis")}. The {POINT.key.get_reference(phrase="point")} (-2, 4) is two {UNIT.key.get_reference(phrase="units")} to the left of the
y-{AXIS.key.get_reference(phrase="axis")} and four {UNIT.key.get_reference(phrase="units")} above the x-{AXIS.key.get_reference(phrase="axis")}. The two
{AXIS.key.get_reference(phrase="axes")} {PARTITIONING.key.get_reference(phrase="partition")} the {PLANE.key.get_reference(phrase="plane")} into four regions, one
in each combination of positive/negative x and y.
"""


CARTESIAN_PLANE = _CartesianPlane(
    key=DefinitionKey(
        name="Cartesian plane",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("xy-plane", "coordinate plane"),
)
