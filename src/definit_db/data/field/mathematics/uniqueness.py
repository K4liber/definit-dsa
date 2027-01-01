from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.solution import SOLUTION


class _Uniqueness(Definition):
    forms = ("unique", "uniquely")

    plain_mentions = (
        "context",
        "means",
    )

    def _get_content(self) -> str:
        return f"""
Uniqueness means that there is exactly one
{OBJECT.key.get_reference("object")} satisfying a given description, within the intended context.

---

The equation x + 5 = 8 has a unique {SOLUTION.key.get_reference(phrase="solution")}: exactly one
{OBJECT.key.get_reference("object")} x = 3
satisfies it. No other value works.

:::question
The equation `x + 2 = 5` has only the {SOLUTION.key.get_reference(phrase="solution")} `x = 3`, and no other value works. Which option best classifies this?
- A) A {PROBLEM.key.get_reference(phrase="problem")} with no answer
- B) Uniqueness: there is exactly one {OBJECT.key.get_reference(phrase="object")} satisfying a given description
- C) A {SEQUENCE.key.get_reference(phrase="sequence")} of {SOLUTION.key.get_reference(phrase="solutions")}
- D) That every {OBJECT.key.get_reference(phrase="object")} occurs at most once in a {COLLECTION.key.get_reference(phrase="collection")}
Correct: B
:::
"""


UNIQUENESS = _Uniqueness(
    key=DefinitionKey(
        name="uniqueness",
        field=FieldName.MATHEMATICS,
    )
)
