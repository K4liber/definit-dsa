from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.angle import ANGLE
from definit_db.data.field.mathematics.diameter import DIAMETER
from definit_db.data.field.mathematics.point import POINT


class _Sine(Definition):
    def _get_content(self) -> str:
        return f"""
The sine of an {ANGLE.key.get_reference(phrase="angle")} is the vertical coordinate of the {POINT.key.get_reference(phrase="point")} reached by
turning through that {ANGLE.key.get_reference(phrase="angle")} on a circle with center at the origin and {DIAMETER.key.get_reference(phrase="diameter")} 2,
starting at `(1, 0)` and turning counterclockwise for positive {ANGLE.key.get_reference(phrase="angles")}.

---

A quarter turn takes `(1, 0)` to `(0, 1)`, so `sin(90°) = 1`. A half turn takes it to `(-1, 0)`, so
`sin(180°) = 0`.

:::question
The sine of an {ANGLE.key.get_reference(phrase="angle")} is the vertical coordinate of the {POINT.key.get_reference(phrase="point")} reached by turning through that {ANGLE.key.get_reference(phrase="angle")} on a circle with {DIAMETER.key.get_reference(phrase="diameter")} 2. A quarter turn takes (1, 0) to (0, 1). What is sin(90°)?
- A) 0
- B) 1
- C) 0.5
- D) -1
Correct: B
:::
"""


SINE = _Sine(
    key=DefinitionKey(name="sine", field=FieldName.MATHEMATICS),
    aliases=("sin",),
)
