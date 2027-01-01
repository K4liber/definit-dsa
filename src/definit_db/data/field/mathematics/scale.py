from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.set import SET
from definit_db.data.field.mathematics.unit import UNIT


class _Scale(Definition):
    forms = (
        "scales",
        "scaled",
        "scaling",
    )

    plain_mentions = (
        "measure",
        "measured",
        "point",
        "reference",
        "Temperature",
    )

    def _get_content(self) -> str:
        return f"""
An {ORDER.key.get_reference(phrase="ordered")} {SET.key.get_reference(phrase="set")} of reference values that is used to measure and compare quantities.
A scale fixes the zero point and
the {UNIT.key.get_reference(phrase="unit")}, so that each measured quantity gets a number on the scale, and two quantities can be
compared directly only when they are expressed on the same scale.

---

Temperature is measured on the Celsius scale, where 0 is the freezing point of water and 100 is its boiling point.
Because 20 °C and 30 °C are numbers on the same scale, they can be compared
directly: 30 is warmer.

:::question
In this example, why can 20 °C and 30 °C be compared directly?
- A) Because Celsius is the only possible {UNIT.key.get_reference(phrase="unit")}
- B) Because they are numbers on the same scale, which fixes the zero point and the {UNIT.key.get_reference(phrase="unit")}
- C) Because they are {ORDER.key.get_reference(phrase="ordered")} differently
- D) Because temperature has no zero point
Correct: B
:::
"""


SCALE = _Scale(
    key=DefinitionKey(
        name="scale",
        field=FieldName.MATHEMATICS,
    ),
)
