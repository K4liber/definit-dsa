from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.point import POINT
from definit_db.data.field.mathematics.transformation import TRANSFORMATION
from definit_db.data.field.mathematics.vector import VECTOR


class _Translation(Definition):
    forms = (
        "shifts",
        "shifted",
        "shifting",
    )

    def _get_content(self) -> str:
        return f"""
A {TRANSFORMATION.key.get_reference(phrase="transformation")} that moves every 
{POINT.key.get_reference(phrase="point")} of an {OBJECT.key.get_reference(phrase="object")} by the same {VECTOR.key.get_reference(phrase="vector")},
without changing its orientation, size, or shape.

---

Translating the {POINT.key.get_reference(phrase="point")} (2, 3) by the {VECTOR.key.get_reference(phrase="vector")} (5, 0) produces the {POINT.key.get_reference(phrase="point")} (7, 3): every
{POINT.key.get_reference(phrase="point")} shifts the same amount in the same direction, so the {OBJECT.key.get_reference(phrase="object")} keeps its shape
and orientation.

:::question
In this example, which {POINT.key.get_reference(phrase="point")} does translating (2, 3) by the {VECTOR.key.get_reference(phrase="vector")} (5, 0) produce?
- A) (2, 8)
- B) (-3, 3)
- C) (5, 0)
- D) (7, 3)
Correct: D
:::
"""


TRANSLATION = _Translation(
    key=DefinitionKey(
        name="translation",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["shift"],
)
