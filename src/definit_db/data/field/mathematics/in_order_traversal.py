from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.binary_tree import BINARY_TREE
from definit_db.data.field.mathematics.binary_tree_traversal import BINARY_TREE_TRAVERSAL
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.subtree import SUBTREE


class _InOrderTraversal(Definition):
    def _get_content(self) -> str:
        return f"""
A {BINARY_TREE_TRAVERSAL.key.get_reference("binary tree traversal")} of a {BINARY_TREE.key.get_reference("binary tree")}
where, for each {NODE.key.get_reference("node")}, the left {SUBTREE.key.get_reference("subtree")} is visited first, then
the {NODE.key.get_reference(phrase="node")} itself, and then the right {SUBTREE.key.get_reference(phrase="subtree")}.

---

Take a {BINARY_TREE.key.get_reference("binary tree")} where {NODE.key.get_reference("node")} "A" has left
{CHILD.key.get_reference("child")} "B" and right {CHILD.key.get_reference(phrase="child")} "C". An in-order traversal
visits the left {SUBTREE.key.get_reference("subtree")} first ("B"), then the {NODE.key.get_reference(phrase="node")}
itself ("A"), and finally the right {SUBTREE.key.get_reference(phrase="subtree")} ("C"), reporting the
{NODE.key.get_reference("nodes")} in the {ORDER.key.get_reference(phrase="order")} "B", "A", "C".

:::question
For a {BINARY_TREE.key.get_reference(phrase="binary tree")} where {NODE.key.get_reference(phrase="node")} X has left {CHILD.key.get_reference(phrase="child")} Y and right {CHILD.key.get_reference(phrase="child")} Z, and Z has left {CHILD.key.get_reference(phrase="child")} W, in which {ORDER.key.get_reference(phrase="order")} does an in-order traversal report the {NODE.key.get_reference(phrase="nodes")}?
- A) X, Y, Z, W
- B) Y, X, W, Z
- C) Y, X, Z, W
- D) W, Z, Y, X
Correct: B
:::
"""


IN_ORDER_TRAVERSAL = _InOrderTraversal(
    key=DefinitionKey(
        name="in-order traversal",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["inorder traversal", "symmetric traversal"],
)
