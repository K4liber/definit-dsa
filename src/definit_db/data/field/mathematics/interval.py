from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.real_number import REAL_NUMBER
from definit_db.data.field.mathematics.set import SET


class _Interval(Definition):
    forms = (
        "intervals",
        "ranges",
        "ranging",
    )

    def _get_content(self) -> str:
        return f"""
An interval is a {SET.key.get_reference(phrase="set")} of {REAL_NUMBER.key.get_reference(phrase="real numbers")}
between two endpoints. Each endpoint may be included in or excluded from the interval.

---

The interval [2, 5] is the {SET.key.get_reference(phrase="set")} of 
{REAL_NUMBER.key.get_reference(phrase="real numbers")} from 2 to 5, including both endpoints.
The interval (2, 5) is the same {SET.key.get_reference(phrase="set")}, except the endpoints 2 and 5 are excluded.

:::question
Which interval includes 5 but excludes 2?
- A) [2, 5]
- B) (2, 5)
- C) [2, 5)
- D) (2, 5]
Correct: D
:::
"""


INTERVAL = _Interval(
    key=DefinitionKey(
        name="interval",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["range"],
)
