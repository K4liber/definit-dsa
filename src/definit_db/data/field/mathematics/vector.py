from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.axis import AXIS
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.point import POINT
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.set import SET
from definit_db.data.field.mathematics.space import SPACE
from definit_db.data.field.mathematics.unit import UNIT


class _Vector(Definition):
    forms = ("vectors",)

    def _get_content(self) -> str:
        return f"""
An {ORDER.key.get_reference(phrase="ordered")} {SEQUENCE.key.get_reference("sequence")} of
numbers, often used to represent a {POINT.key.get_reference(phrase="point")} or a direction in
{SPACE.key.get_reference(phrase="space")}.

---

The {SEQUENCE.key.get_reference("sequence")} ("2", "3") is a vector of two numbers:
it can represent the {POINT.key.get_reference(phrase="point")} two {UNIT.key.get_reference(phrase="units")} along one {AXIS.key.get_reference(phrase="axis")} and three {UNIT.key.get_reference(phrase="units")} along
another, or the direction {POINT.key.get_reference(phrase="pointing")} that way from the origin.

:::question
What is a vector?
- A) A single number
- B) An {ORDER.key.get_reference(phrase="ordered")} {SEQUENCE.key.get_reference(phrase="sequence")} of numbers, often representing a {POINT.key.get_reference(phrase="point")} or a direction in {SPACE.key.get_reference(phrase="space")}
- C) An {ORDER.key.get_reference(phrase="unordered")} {SET.key.get_reference(phrase="set")} of numbers
- D) A circle
Correct: B
:::
"""


VECTOR = _Vector(
    key=DefinitionKey(
        name="vector",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["Euclidean vector"],
)
