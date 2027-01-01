from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.binary_tree import BINARY_TREE
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.order import ORDER


class _BinaryTreeTraversal(Definition):
    def _get_content(self) -> str:
        return f"""
A procedure for visiting each {NODE.key.get_reference("node")} in a
{BINARY_TREE.key.get_reference("binary tree")} in a specified {ORDER.key.get_reference(phrase="order")}.

---

Take a {BINARY_TREE.key.get_reference("binary tree")} where {NODE.key.get_reference("node")} "A" has
{CHILD.key.get_reference(phrase="children")} "B" and "C". A binary tree traversal that visits a
{NODE.key.get_reference(phrase="node")} before its {CHILD.key.get_reference(phrase="children")} would report the
{NODE.key.get_reference("nodes")} in the {ORDER.key.get_reference(phrase="order")} "A", "B", "C", touching each
{NODE.key.get_reference(phrase="node")}
exactly once.

:::question
For a {BINARY_TREE.key.get_reference(phrase="binary tree")} where {NODE.key.get_reference(phrase="node")} X has {CHILD.key.get_reference(phrase="children")} Y and Z, and Z has left {CHILD.key.get_reference(phrase="child")} W, which {ORDER.key.get_reference(phrase="order")} visits every {NODE.key.get_reference(phrase="node")} before its {CHILD.key.get_reference(phrase="children")} and visits left {CHILD.key.get_reference(phrase="children")} before right {CHILD.key.get_reference(phrase="children")}?
- A) X, Y, Z, W
- B) W, Z, Y, X
- C) X, Z, W, Y
- D) Y, X, W, Z
Correct: A
:::
"""


BINARY_TREE_TRAVERSAL = _BinaryTreeTraversal(
    key=DefinitionKey(
        name="binary tree traversal",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("tree traversal",),
)
