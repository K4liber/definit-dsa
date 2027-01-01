from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.stack import STACK
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.randomness import RANDOMNESS
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _LastInFirstOut(Definition):
    def _get_content(self) -> str:
        return f"""
A principle of {ORDER.key.get_reference()} for a {SEQUENCE.key.get_reference()} where the most recently added
{ITEM.key.get_reference(phrase="element")} is the first one to 
be removed.

---

A {STACK.key.get_reference(phrase="stack")} of plates follows last in first out: you add and remove plates only from the
top, so the plate
added most recently is the first one taken off.

:::question
A {STACK.key.get_reference(phrase="stack")} contains a red plate at the bottom, a blue plate above it, and a green plate on top. Which plate is removed first?
- A) Red
- B) Blue
- C) Green
- D) All of them
Correct: C
:::
"""


LAST_IN_FIRST_OUT = _LastInFirstOut(
    DefinitionKey(name="last in first out", field=FieldName.MATHEMATICS),
    aliases=["LIFO"],
)
