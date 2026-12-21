from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.object import OBJECT
from definit_db.data.field.mathematics.definitions.problem.solution import SOLUTION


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
"""


UNIQUENESS = _Uniqueness(
    key=DefinitionKey(
        name="uniqueness",
        field=FieldName.MATHEMATICS,
    )
)
