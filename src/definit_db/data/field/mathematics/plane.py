from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.distinctness import DISTINCTNESS
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.point import POINT


class _Plane(Definition):
    plain_mentions = ("finite",)

    def _get_content(self) -> str:
        return f"""
A plane is a flat, two-dimensional surface that extends indefinitely. It is the geometric {OBJECT.key.get_reference()} 
on which {POINT.key.get_reference(phrase="points")}, lines, and figures are studied: any two {DISTINCTNESS.key.get_reference(phrase="distinct")} {POINT.key.get_reference(phrase="points")}
in a plane determine a straight line 
that lies entirely within it.

---

A sheet of paper is a finite region of a plane; idealized, the plane extends without end in every direction. 
A straight line drawn between any two {POINT.key.get_reference(phrase="points")} on the sheet stays on the same flat surface, illustrating that the
line lies within the plane.

:::question
What is a plane?
- A) An exact position with no size or shape
- B) A {POINT.key.get_reference(phrase="point")} where two lines meet
- C) A flat, two-dimensional surface that extends indefinitely, on which {POINT.key.get_reference(phrase="points")}, lines, and figures are studied
- D) A finite sheet of paper and nothing more
Correct: C
:::
"""


PLANE = _Plane(
    key=DefinitionKey(
        name="plane",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["flat surface"],
)
