from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.angle import ANGLE


class _Perpendicular(Definition):
    plain_mentions = (
        "called",
        "edge",
        "parallel",
    )

    def _get_content(self) -> str:
        return f"""
Two lines are perpendicular when they meet at an {ANGLE.key.get_reference()} of 90° (a right
{ANGLE.key.get_reference(phrase="angle")}). Each of the
lines is then called a perpendicular of the other, and turning one of them by 90° makes it parallel to the other.

---

On a sheet of paper, the top edge and the left edge are perpendicular: they meet in a corner, which is an
{ANGLE.key.get_reference()} of 90°. The top edge and a diagonal drawn across the paper are not perpendicular,
because they meet at an {ANGLE.key.get_reference()} that is not 90°.

:::question
When are two lines perpendicular?
- A) When they meet at an {ANGLE.key.get_reference(phrase="angle")} of 90°: a right {ANGLE.key.get_reference(phrase="angle")}
- B) When they never meet
- C) When they meet at an {ANGLE.key.get_reference(phrase="angle")} of 180°
- D) When turning one of them by 90° makes it parallel to the other
Correct: A
:::
"""


PERPENDICULAR = _Perpendicular(
    key=DefinitionKey(
        name="perpendicular",
        field=FieldName.MATHEMATICS,
    ),
)
