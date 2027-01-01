from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.binary_tree import BINARY_TREE
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.in_order_traversal import IN_ORDER_TRAVERSAL
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.parent import PARENT
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.subtree import SUBTREE


class _TreeRotation(Definition):
    forms = ("rotation",)

    def _get_content(self) -> str:
        return f"""
An {OPERATION.key.get_reference(phrase="operation")} on a {BINARY_TREE.key.get_reference(phrase="binary tree")} that
changes the structure without disturbing the {ORDER.key.get_reference(phrase="order")} of the
{NODE.key.get_reference(phrase="nodes")}. A rotation moves a
{NODE.key.get_reference(phrase="node")} down and brings its {CHILD.key.get_reference(phrase="child")} up, preserving the
in-{ORDER.key.get_reference(phrase="order")} {SEQUENCE.key.get_reference(phrase="sequence")} of
{ITEM.key.get_reference(phrase="elements")}.

---

Consider a {BINARY_TREE.key.get_reference(phrase="binary tree")} where {NODE.key.get_reference(phrase="node")} "A" has a
right {CHILD.key.get_reference(phrase="child")} "B". A left rotation at "A" makes "B" the new
{PARENT.key.get_reference(phrase="parent")}: "B" takes the
place of "A", and "A" becomes the left {CHILD.key.get_reference(phrase="child")} of "B". The
{IN_ORDER_TRAVERSAL.key.get_reference(phrase="in-order traversal")} remains
unchanged — any {SUBTREE.key.get_reference(phrase="subtree")} that was between "A" and "B" stays between them after the
rotation.

:::question
In this example, what stays unchanged by the left rotation?
- A) The position of every {NODE.key.get_reference(phrase="node")}
- B) The in-{ORDER.key.get_reference(phrase="order")} {SEQUENCE.key.get_reference(phrase="sequence")} of {ITEM.key.get_reference(phrase="elements")}
- C) The number of {NODE.key.get_reference(phrase="nodes")}
- D) The {PARENT.key.get_reference(phrase="parent")} of every {NODE.key.get_reference(phrase="node")}
Correct: B
:::
"""


TREE_ROTATION = _TreeRotation(
    key=DefinitionKey(
        name="tree_rotation",
        field=FieldName.MATHEMATICS,
    )
)
