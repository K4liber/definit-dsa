from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.binary_tree import BINARY_TREE
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.subtree import SUBTREE
from definit_db.data.field.mathematics.tree import TREE
from definit_db.data.field.mathematics.tree_height import TREE_HEIGHT


class _BalancedBinaryTree(Definition):
    forms = (
        "balance",
        "balanced",
        "balances",
        "self-balancing",
        "balancing",
        "rebalances",
    )

    plain_mentions = (
        "means",
        "type",
    )

    def _get_content(self) -> str:
        return f"""
A type of {BINARY_TREE.key.get_reference(phrase="binary tree")} in which the
{TREE_HEIGHT.key.get_reference(phrase="height")} of the two
{SUBTREE.key.get_reference(phrase="subtrees")} of every {NODE.key.get_reference(phrase="node")} never differs by more
than one. This means that for any given {NODE.key.get_reference(phrase="node")} in the
{TREE.key.get_reference(phrase="tree")}, the {TREE_HEIGHT.key.get_reference(phrase="height")} of its left and
right {SUBTREE.key.get_reference(phrase="subtrees")} can
differ by at most one.

---

Build a {BINARY_TREE.key.get_reference(phrase="binary tree")} where {NODE.key.get_reference(phrase="node")} "A" has
{CHILD.key.get_reference(phrase="children")} "B" and "C", and "B" has a single {CHILD.key.get_reference(phrase="child")}
"D". At "A" the left {SUBTREE.key.get_reference(phrase="subtree")} (B, D) has
{TREE_HEIGHT.key.get_reference(phrase="height")} 1 and the right
{SUBTREE.key.get_reference(phrase="subtree")} (C) has {TREE_HEIGHT.key.get_reference(phrase="height")} 0; the
difference is 1, so the
{TREE.key.get_reference(phrase="tree")} is a balanced binary
tree.

:::question
In this example, what makes this {BINARY_TREE.key.get_reference(phrase="binary tree")} balanced?
- A) When every {NODE.key.get_reference(phrase="node")} has exactly two {CHILD.key.get_reference(phrase="children")}
- B) When the {TREE_HEIGHT.key.get_reference(phrase="height")} of the two {SUBTREE.key.get_reference(phrase="subtrees")} of every {NODE.key.get_reference(phrase="node")} never differs by more than one
- C) When all {NODE.key.get_reference(phrase="nodes")} are at the same {TREE_HEIGHT.key.get_reference(phrase="height")}
- D) When every {NODE.key.get_reference(phrase="node")} has 0 or 2 {CHILD.key.get_reference(phrase="children")}
Correct: B
:::
"""


BALANCED_BINARY_TREE = _BalancedBinaryTree(
    key=DefinitionKey(
        name="balanced_binary_tree",
        field=FieldName.MATHEMATICS,
    )
)
