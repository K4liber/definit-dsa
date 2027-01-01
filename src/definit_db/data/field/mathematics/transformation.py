from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.point import POINT


class _Transformation(Definition):
    forms = (
        "transformations",
        "transforms",
        "transforming",
        "transformed",
    )

    def _get_content(self) -> str:
        return f"""
An {OPERATION.key.get_reference(phrase="operation")} applied to an 
{OBJECT.key.get_reference(phrase="object")} that changes its position, orientation, size, or shape, producing 
a new configuration of the same {OBJECT.key.get_reference(phrase="object")}.

---

Applying a transformation to the {POINT.key.get_reference(phrase="point")} (2, 3) can move it to the {POINT.key.get_reference(phrase="point")} (7, 3): the {POINT.key.get_reference(phrase="point")}'s position changes,
but it is still a {POINT.key.get_reference(phrase="point")} — the same {OBJECT.key.get_reference(phrase="object")} in a new configuration.

:::question
A transformation moves the {POINT.key.get_reference(phrase="point")} (2, 3) to (2, 8). What changes?
- A) The {OBJECT.key.get_reference(phrase="object")}'s kind
- B) The position
- C) The number of {POINT.key.get_reference(phrase="points")}
- D) Nothing
Correct: B
:::
"""


TRANSFORMATION = _Transformation(
    key=DefinitionKey(
        name="transformation",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["transform"],
)
