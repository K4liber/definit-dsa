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


class _MaxHeap(Definition):
    def _get_content(self) -> str:
        return f"""
A {BINARY_HEAP.key.get_reference("binary heap")} in which the {KEY.key.get_reference(phrase="key")} at each
{NODE.key.get_reference("node")} is greater than or equal to the {KEY.key.get_reference(phrase="keys")} of its
{CHILD.key.get_reference("children")}.

Equivalently, the maximum {ITEM.key.get_reference(phrase="element")} is {STORAGE.key.get_reference(phrase="stored")} at the {ROOT.key.get_reference("root")}.

---

Arrange values in a {BINARY_HEAP.key.get_reference("binary heap")}: the {ROOT.key.get_reference("root")} "9" has
{CHILD.key.get_reference(phrase="children")} "7" and "6", and "7" has {CHILD.key.get_reference(phrase="children")} "3"
and "5". Every {PARENT.key.get_reference(phrase="parent")}'s {KEY.key.get_reference(phrase="key")}
is greater than or equal to its 
{CHILD.key.get_reference(phrase="children")}'s ("9" ≥ "7" and "6"; "7" ≥ "3" and "5"), so the largest
{ITEM.key.get_reference(phrase="element")} "9" sits at the {ROOT.key.get_reference(phrase="root")} and can be read in a
single step.

:::question
In this example, how does each {PARENT.key.get_reference(phrase="parent")}'s {KEY.key.get_reference(phrase="key")} compare to its {CHILD.key.get_reference(phrase="children")}'s {KEY.key.get_reference(phrase="keys")}?
- A) Less than or equal to them
- B) Equal to their sum
- C) Unrelated
- D) Greater than or equal to them
Correct: D
:::
"""


MAX_HEAP = _MaxHeap(
    key=DefinitionKey(
        name="max-heap",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["maximum heap"],
)
