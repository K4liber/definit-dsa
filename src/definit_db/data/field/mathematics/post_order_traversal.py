from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.binary_tree import BINARY_TREE
from definit_db.data.field.mathematics.binary_tree_traversal import BINARY_TREE_TRAVERSAL
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.subtree import SUBTREE


class _PostOrderTraversal(Definition):
    def _get_content(self) -> str:
        return f"""
A {BINARY_TREE_TRAVERSAL.key.get_reference("binary tree traversal")} of a {BINARY_TREE.key.get_reference("binary tree")}
where, for each {NODE.key.get_reference("node")}, the left {SUBTREE.key.get_reference("subtree")} is visited first, then
the right {SUBTREE.key.get_reference(phrase="subtree")}, and then the {NODE.key.get_reference(phrase="node")} itself.

---

Take a {BINARY_TREE.key.get_reference("binary tree")} where {NODE.key.get_reference("node")} "A" has left
{CHILD.key.get_reference("child")} "B" and right {CHILD.key.get_reference(phrase="child")} "C". A post-order traversal
visits the left {SUBTREE.key.get_reference("subtree")} first ("B"), then the right
{SUBTREE.key.get_reference(phrase="subtree")} ("C"), and finally the {NODE.key.get_reference(phrase="node")} itself
("A"), reporting the {NODE.key.get_reference("nodes")} in the {ORDER.key.get_reference(phrase="order")} "B", "C", "A".

:::question
In this example, in which {ORDER.key.get_reference(phrase="order")} does a post-{ORDER.key.get_reference(phrase="order")} {BINARY_TREE_TRAVERSAL.key.get_reference(phrase="binary tree traversal")} report the {NODE.key.get_reference(phrase="nodes")}?
- A) "A, B, C"
- B) "B, A, C"
- C) "B, C, A"
- D) "C, B, A"
Correct: C
:::
"""


POST_ORDER_TRAVERSAL = _PostOrderTraversal(
    key=DefinitionKey(
        name="post-order traversal",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["postorder traversal"],
)
