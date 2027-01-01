from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.lopsided import LOPSIDED
from definit_db.data.field.mathematics.balanced_binary_tree import BALANCED_BINARY_TREE
from definit_db.data.field.mathematics.binary_tree import BINARY_TREE
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.leaf import LEAF
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.subtree import SUBTREE
from definit_db.data.field.mathematics.tree import TREE
from definit_db.data.field.mathematics.tree_height import TREE_HEIGHT


class _UnbalancedBinaryTree(Definition):
    def _get_content(self) -> str:
        return f"""
A {BINARY_TREE.key.get_reference(phrase="binary tree")} that does not satisfy the 
{BALANCED_BINARY_TREE.key.get_reference(phrase="balanced binary tree")} property. In an unbalanced binary tree, 
the {TREE_HEIGHT.key.get_reference(phrase="height")} of the two {SUBTREE.key.get_reference(phrase="subtrees")} of
at least one
{NODE.key.get_reference(phrase="node")} differs by more than one.

---

Take a {BINARY_TREE.key.get_reference(phrase="binary tree")} where {NODE.key.get_reference(phrase="node")} "A" has left
{CHILD.key.get_reference(phrase="child")} "B" and right {CHILD.key.get_reference(phrase="child")} "C". On the left side
the {NODE.key.get_reference(phrase="nodes")} form a chain: "B" has left {CHILD.key.get_reference(phrase="child")} "D",
and "D" has left {CHILD.key.get_reference(phrase="child")} "E". At "A" the left
{SUBTREE.key.get_reference(phrase="subtree")} (B, D, E) has {TREE_HEIGHT.key.get_reference(phrase="height")} 2
while the right
{SUBTREE.key.get_reference(phrase="subtree")} (C) has {TREE_HEIGHT.key.get_reference(phrase="height")} 0 — a
difference of two — so the
{BALANCED_BINARY_TREE.key.get_reference(phrase="balance")} property fails and the
{TREE.key.get_reference(phrase="tree")} is {LOPSIDED.key.get_reference(phrase="unbalanced")}.

:::question
At {NODE.key.get_reference(phrase="node")} A, the left {SUBTREE.key.get_reference(phrase="subtree")} has {TREE_HEIGHT.key.get_reference(phrase="height")} 3 and the right {SUBTREE.key.get_reference(phrase="subtree")} has {TREE_HEIGHT.key.get_reference(phrase="height")} 1. Why is the {BINARY_TREE.key.get_reference(phrase="binary tree")} {LOPSIDED.key.get_reference(phrase="unbalanced")}?
- A) When it has no {NODE.key.get_reference(phrase="nodes")}
- B) When it is full
- C) When the {TREE_HEIGHT.key.get_reference(phrase="heights")} of the two {SUBTREE.key.get_reference(phrase="subtrees")} of at least one {NODE.key.get_reference(phrase="node")} differ by more than one
- D) When all {LEAF.key.get_reference(phrase="leaves")} have the same {TREE_HEIGHT.key.get_reference(phrase="height")}
Correct: C
:::
"""


UNBALANCED_BINARY_TREE = _UnbalancedBinaryTree(
    key=DefinitionKey(
        name="unbalanced_binary_tree",
        field=FieldName.MATHEMATICS,
    )
)
