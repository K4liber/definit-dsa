from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.key import KEY
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.binary_heap import BINARY_HEAP
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.parent import PARENT
from definit_db.data.field.mathematics.root import ROOT


class _MinHeap(Definition):
    def _get_content(self) -> str:
        return f"""
A {BINARY_HEAP.key.get_reference("binary heap")} in which the {KEY.key.get_reference(phrase="key")} at each
{NODE.key.get_reference("node")} is less than or equal to the {KEY.key.get_reference(phrase="keys")} of its
{CHILD.key.get_reference("children")}.

Equivalently, the minimum {ITEM.key.get_reference(phrase="element")} is {STORAGE.key.get_reference(phrase="stored")} at the {ROOT.key.get_reference("root")}.

---

Arrange values in a {BINARY_HEAP.key.get_reference("binary heap")}: the {ROOT.key.get_reference("root")} "1" has
{CHILD.key.get_reference(phrase="children")} "3" and "2", and "3" has {CHILD.key.get_reference(phrase="children")} "5"
and "4". Every {PARENT.key.get_reference(phrase="parent")}'s {KEY.key.get_reference(phrase="key")} is less than or
equal to its
{CHILD.key.get_reference(phrase="children")}'s ("1" ≤ "3" and "2"; "3" ≤ "5" and "4"), so the smallest
{ITEM.key.get_reference(phrase="element")} "1" sits at the {ROOT.key.get_reference(phrase="root")} and can be read in a
single step.

:::question
In this example, where is the minimum {ITEM.key.get_reference(phrase="element")} {STORAGE.key.get_reference(phrase="stored")}?
- A) At a {CHILD.key.get_reference(phrase="child")} of the {ROOT.key.get_reference(phrase="root")}
- B) At the {ROOT.key.get_reference(phrase="root")}
- C) In the middle
- D) At the last position
Correct: B
:::
"""


MIN_HEAP = _MinHeap(
    key=DefinitionKey(
        name="min-heap",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["minimum heap"],
)
