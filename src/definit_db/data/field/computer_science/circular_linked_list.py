from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.linked_list import LINKED_LIST
from definit_db.data.field.mathematics.cycle import CYCLE
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.node import NODE


class _CircularLinkedList(Definition):
    plain_mentions = ("points",)

    def _get_content(self) -> str:
        return f"""
A {LINKED_LIST.key.get_reference("linked list")} in which the last 
{NODE.key.get_reference("node")} points back to the first {NODE.key.get_reference(phrase="node")}.

This forms a {CYCLE.key.get_reference("cycle")} and allows traversal to wrap around indefinitely.

---

For example, three {NODE.key.get_reference(phrase="nodes")} holding 7, 9, and 2 can be {EDGE.key.get_reference(phrase="linked")} so that the last
{NODE.key.get_reference(phrase="node")} points back to the first:
7 → 9 → 2 → (back to 7). Starting at the {NODE.key.get_reference(phrase="node")} holding 7 and following each
{EDGE.key.get_reference(phrase="link")} visits 7, 9, 2, 7, 9, 2, ... 
repeating forever instead of reaching an end.

:::question
What makes a {LINKED_LIST.key.get_reference(phrase="linked list")} circular?
- A) It has no {NODE.key.get_reference(phrase="nodes")}
- B) The last {NODE.key.get_reference(phrase="node")} points back to the first {NODE.key.get_reference(phrase="node")}, forming a {CYCLE.key.get_reference(phrase="cycle")}
- C) It is very short
- D) It has two heads
Correct: B
:::
"""


CIRCULAR_LINKED_LIST = _CircularLinkedList(
    key=DefinitionKey(
        name="circular linked list",
        field=FieldName.COMPUTER_SCIENCE,
    )
)
