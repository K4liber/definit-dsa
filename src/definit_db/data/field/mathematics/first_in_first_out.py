from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _FirstInFirstOut(Definition):
    def _get_content(self) -> str:
        return f"""
A principle of {ORDER.key.get_reference()} for a {SEQUENCE.key.get_reference()} in which the earliest added
{ITEM.key.get_reference(phrase="element")} is the first one to be removed.

---

A line of customers waiting at a counter follows first in first out: the person who joined the line earliest is the
first one served.

:::question
Customers A, B, C, D, and E are in a line, with A first and E last. Who is served second?
- A) Customer A
- B) Customer B
- C) Customer C
- D) Customer E
Correct: B
:::
"""


FIRST_IN_FIRST_OUT = _FirstInFirstOut(
    DefinitionKey(name="first in first out", field=FieldName.MATHEMATICS),
    aliases=("FIFO", "first-in-first-out"),
)
