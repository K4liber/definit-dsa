from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.scale import SCALE
from definit_db.data.field.mathematics.set import SET
from definit_db.data.field.mathematics.unit import UNIT


class _Metric(Definition):
    forms = (
        "measures",
        "metrics",
        "measured",
        "measuring",
    )

    plain_mentions = ("direct",)

    def _get_content(self) -> str:
        return f"""
A quantifiable measure, expressed as a number, used to evaluate, compare, or
describe something. A metric assigns a numerical value to each {OBJECT.key.get_reference(phrase="instance")}
being studied so that they can be compared on a common {SCALE.key.get_reference()}.

---

For a fleet of vehicles, fuel consumption in liters per 100 km is a metric: each vehicle receives a
number (e.g. 6.5, 8.2, 11.0), allowing direct comparison — a vehicle rated 6.5
uses less fuel than one rated 8.2.

:::question
Vehicles receive fuel-use numbers 7.1 and 9.4 so they can be compared on a common {SCALE.key.get_reference(phrase="scale")}. Which option best classifies these numbers?
- A) A metric: a quantifiable measure, expressed as a number, that assigns a numerical value to each {OBJECT.key.get_reference(phrase="object")} being studied so they can be compared on a common {SCALE.key.get_reference(phrase="scale")}
- B) A {UNIT.key.get_reference(phrase="unit")} of time
- C) The starting {OBJECT.key.get_reference(phrase="object")} on a {SCALE.key.get_reference(phrase="scale")}
- D) A {SET.key.get_reference(phrase="set")} of vehicles
Correct: A
:::
"""


METRIC = _Metric(
    key=DefinitionKey(
        name="metric",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["performance measure", "measure"],
)
