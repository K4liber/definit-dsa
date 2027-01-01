from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.complete_binary_tree import COMPLETE_BINARY_TREE
from definit_db.data.field.mathematics.heap_tree import HEAP_TREE
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.parent import PARENT
from definit_db.data.field.mathematics.root import ROOT


class _BinaryHeap(Definition):
    def _get_content(self) -> str:
        return f"""
A {HEAP_TREE.key.get_reference("heap")} that is structured as a
{COMPLETE_BINARY_TREE.key.get_reference("complete binary tree")}.

---

Arrange values in a {COMPLETE_BINARY_TREE.key.get_reference("complete binary tree")}: the
{ROOT.key.get_reference(phrase="root")} "9" has
{CHILD.key.get_reference(phrase="children")} "7" and "6", and "7" has {CHILD.key.get_reference(phrase="children")} "3"
and "5". Every level is filled from left to right, so the shape is a
{COMPLETE_BINARY_TREE.key.get_reference(phrase="complete binary tree")}, and each
{PARENT.key.get_reference(phrase="parent")} is at least as large as its {CHILD.key.get_reference(phrase="children")}
("9" ≥ "7" and "6"; "7" ≥ "3" and "5"), satisfying the {HEAP_TREE.key.get_reference("heap")} property. Together these
make it a binary heap.

:::question
Which {ROOT.key.get_reference(phrase="root")} and {CHILD.key.get_reference(phrase="children")} do not satisfy the {HEAP_TREE.key.get_reference(phrase="heap")} property from the example, where a {PARENT.key.get_reference(phrase="parent")} is at least as large as its {CHILD.key.get_reference(phrase="children")}?
- A) A {ROOT.key.get_reference(phrase="root")} of 9 with {CHILD.key.get_reference(phrase="children")} 7 and 6
- B) A {ROOT.key.get_reference(phrase="root")} of 4 with {CHILD.key.get_reference(phrase="children")} 2 and 3
- C) A {ROOT.key.get_reference(phrase="root")} of 1 with {CHILD.key.get_reference(phrase="children")} 3 and 2
- D) A {ROOT.key.get_reference(phrase="root")} of 5 with {CHILD.key.get_reference(phrase="children")} 5 and 4
Correct: C
:::
"""


BINARY_HEAP = _BinaryHeap(
    key=DefinitionKey(
        name="binary heap",
        field=FieldName.MATHEMATICS,
    )
)
