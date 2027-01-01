from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName


class _Unit(Definition):
    forms = ("units",)

    plain_mentions = ("measuring",)

    def _get_content(self) -> str:
        return """
A unit is a fixed quantity used as a standard for measuring other quantities of the same kind.

---

The second is a unit of time. A wait of 5 seconds is five times as long as a wait of one second.

:::question
A wait of 8 seconds is eight times as long as a wait of one second. Which option best classifies one second in this comparison?
- A) A quantity that changes from one wait to the next
- B) A fixed quantity used as a standard for measuring other quantities of the same kind
- C) The total wait
- D) A standard used only for measuring distances
Correct: B
:::
"""


UNIT = _Unit(
    key=DefinitionKey(
        name="unit",
        field=FieldName.MATHEMATICS,
    ),
)
