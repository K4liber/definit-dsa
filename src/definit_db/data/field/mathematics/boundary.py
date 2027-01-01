from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.bound import BOUND
from definit_db.data.field.mathematics.integer import INTEGER
from definit_db.data.field.mathematics.interval import INTERVAL
from definit_db.data.field.mathematics.set import SET


class _Boundary(Definition):
    forms = ("boundaries",)

    def _get_content(self) -> str:
        return f"""
A {BOUND.key.get_reference()} that marks an endpoint of a {INTERVAL.key.get_reference(phrase="range")}, region, or
{SET.key.get_reference()} of allowed values.
Boundaries delimit where a {INTERVAL.key.get_reference(phrase="range")} begins and ends, separating values inside it
from those outside it.

---

For the {INTEGER.key.get_reference(phrase="integer")} {INTERVAL.key.get_reference(phrase="range")} 0 through 4, the
boundaries are 0 and 4: any value
inside this {INTERVAL.key.get_reference(phrase="range")} is valid, while a
value outside it (such as -1 or 5) crosses a boundary and lies out of {INTERVAL.key.get_reference(phrase="range")}.

:::question
For the {INTEGER.key.get_reference(phrase="integer")} {INTERVAL.key.get_reference(phrase="range")} -2 through 6, which value lies outside it?
- A) -2
- B) 0
- C) 6
- D) 7
Correct: D
:::
"""


BOUNDARY = _Boundary(
    key=DefinitionKey(
        name="boundary",
        field=FieldName.MATHEMATICS,
    )
)
