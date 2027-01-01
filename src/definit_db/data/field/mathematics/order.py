from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.object import OBJECT


class _Order(Definition):
    forms = (
        "arrangement",
        "ordering",
        "orderings",
        "orders",
        "ordered",
        "unordered",
    )

    def _get_content(self) -> str:
        return f"""
Order is the arrangement of the {OBJECT.key.get_reference(phrase="objects")} of a group, fixing which of them comes
first, which comes next, and which comes last. Two groups that contain the same
{OBJECT.key.get_reference(phrase="objects")} have a different order when at least two of the
{OBJECT.key.get_reference(phrase="objects")} have exchanged places.

---

The letters "b", "a", "c" and "a", "c", "b" are the same three {OBJECT.key.get_reference(phrase="objects")}, but
their orders differ: in the first group "b" comes first, while in the second group "a" comes first and "b" comes
last.

:::question
The groups `(a, b, c)` and `(a, c, b)` contain the same {OBJECT.key.get_reference(phrase="objects")}. Which option explains why their orders differ?
- A) Only when they contain different {OBJECT.key.get_reference(phrase="objects")}
- B) When at least two of the {OBJECT.key.get_reference(phrase="objects")} have exchanged places
- C) When one group has more {OBJECT.key.get_reference(phrase="objects")} than the other
- D) Never: the same {OBJECT.key.get_reference(phrase="objects")} always have the same order
Correct: B
:::
"""


ORDER = _Order(
    key=DefinitionKey(
        name="order",
        field=FieldName.MATHEMATICS,
    ),
)
