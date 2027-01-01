from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.axis import AXIS
from definit_db.data.field.mathematics.cartesian_plane import CARTESIAN_PLANE
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.label import LABEL
from definit_db.data.field.mathematics.partitioning import PARTITIONING
from definit_db.data.field.mathematics.perpendicular import PERPENDICULAR
from definit_db.data.field.mathematics.plane import PLANE
from definit_db.data.field.mathematics.point import POINT
from definit_db.data.field.mathematics.quadtree import QUADTREE
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.square import SQUARE


class _Quadrant(Definition):
    forms = ("quadrants",)

    def _get_content(self) -> str:
        return f"""
A quadrant is one of the four regions produced by dividing a two-dimensional {PLANE.key.get_reference()} with two
{PERPENDICULAR.key.get_reference(phrase="perpendicular")} lines (typically the horizontal and vertical
{AXIS.key.get_reference(phrase="axes")} through a
common center). The four {RESULT.key.get_reference(phrase="resulting")}
regions together form a {PARTITIONING.key.get_reference(phrase="partition")} of the original
{PLANE.key.get_reference(phrase="plane")}: they are non-overlapping and cover it completely.

---

In the {CARTESIAN_PLANE.key.get_reference(phrase="Cartesian plane")}, the x-{AXIS.key.get_reference(phrase="axis")} and
y-{AXIS.key.get_reference(phrase="axis")} divide the {PLANE.key.get_reference(phrase="plane")} into four quadrants
{LABEL.key.get_reference(phrase="labeled")} I, II, III, and IV. {POINT.key.get_reference(phrase="Point")} (3, 4) lies in quadrant I (positive x, positive y), while {POINT.key.get_reference(phrase="point")} (-3, 4) lies in
quadrant II (negative x, positive y). A {SQUARE.key.get_reference(phrase="square")} image can also be split into four
equal quadrants — northwest, northeast,
southwest, and southeast — which is the spatial layout a {QUADTREE.key.get_reference(phrase="quadtree")} uses for its
{CHILD.key.get_reference(phrase="child")} regions.

:::question
In the {CARTESIAN_PLANE.key.get_reference(phrase="Cartesian plane")}, which quadrant contains the {POINT.key.get_reference(phrase="point")} (-2, -5)?
- A) Quadrant I
- B) Quadrant II
- C) Quadrant III
- D) Quadrant IV
Correct: C
:::
"""


QUADRANT = _Quadrant(
    key=DefinitionKey(
        name="quadrant",
        field=FieldName.MATHEMATICS,
    )
)
