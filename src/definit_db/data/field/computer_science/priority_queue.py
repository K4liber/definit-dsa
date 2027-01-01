from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.abstract_data_type import ABSTRACT_DATA_TYPE
from definit_db.data.field.computer_science.operation import OPERATION
from definit_db.data.field.computer_science.queue import QUEUE
from definit_db.data.field.mathematics.first_in_first_out import FIRST_IN_FIRST_OUT
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.order import ORDER


class _PriorityQueue(Definition):
    plain_mentions = ("means",)

    def _get_content(self) -> str:
        return f"""
A priority queue is an {ABSTRACT_DATA_TYPE.key.get_reference(phrase="abstract data type")} that 
{OPERATION.key.get_reference(phrase="operates")} similarly 
to a regular {QUEUE.key.get_reference(phrase="queue")} but with an added feature: each 
{ITEM.key.get_reference(phrase="element")} in the priority queue has a 'priority' associated with it. 
{ITEM.key.get_reference(phrase="Elements")} with higher priority are served before 
{ITEM.key.get_reference(phrase="elements")} with lower priority. 
If two {ITEM.key.get_reference(phrase="elements")} have the same priority, their {ORDER.key.get_reference(phrase="order")}
depends on the implementation. A priority queue can instead serve them according to their
{FIRST_IN_FIRST_OUT.key.get_reference(phrase="first in first out")} {ORDER.key.get_reference(phrase="order")}.

---

Suppose a priority queue that serves {ITEM.key.get_reference(phrase="elements")} with the same priority in the {ORDER.key.get_reference(phrase="order")} they arrived receives four tasks in
{ORDER.key.get_reference(phrase="order")} A (priority 1), B (priority 3), C (priority
3), D (priority 2), where a higher 
number means higher priority. They are served in the
{ORDER.key.get_reference(phrase="order")} B, C, D, A: B and C 
share the highest priority, so they are served in the {ORDER.key.get_reference(phrase="order")} they arrived; then
D; finally A, the lowest priority, 
is served last.

:::question
In a priority queue that serves {ITEM.key.get_reference(phrase="elements")} with the same priority in the {ORDER.key.get_reference(phrase="order")} they arrived, X and Y have the same priority, and X arrived first. Which is served first?
- A) X
- B) Y
- C) One is chosen randomly
- D) Neither
Correct: A
:::
"""


PRIORITY_QUEUE = _PriorityQueue(
    key=DefinitionKey(
        name="priority_queue",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["PQ", "heap"],
)
