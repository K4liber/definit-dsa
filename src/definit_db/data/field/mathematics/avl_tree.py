from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.balanced_binary_tree import BALANCED_BINARY_TREE
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.height_balanced_binary_search_tree import HEIGHT_BALANCED_BINARY_SEARCH_TREE
from definit_db.data.field.mathematics.invariant import INVARIANT
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.root import ROOT
from definit_db.data.field.mathematics.subtree import SUBTREE
from definit_db.data.field.mathematics.tree import TREE
from definit_db.data.field.mathematics.tree_height import TREE_HEIGHT
from definit_db.data.field.mathematics.tree_rotation import TREE_ROTATION


class _AVLTree(Definition):
    def _get_content(self) -> str:
        return f"""
A {HEIGHT_BALANCED_BINARY_SEARCH_TREE.key.get_reference(phrase="height-balanced binary search tree")} that keeps itself
{BALANCED_BINARY_TREE.key.get_reference(phrase="balanced")} automatically: after every insertion or deletion it
restores the {INVARIANT.key.get_reference(phrase="invariant")} that, for any
{NODE.key.get_reference(phrase="node")}, the {TREE_HEIGHT.key.get_reference(phrase="heights")} of the left and right
{SUBTREE.key.get_reference(phrase="subtrees")} differ by at most one. When a {NODE.key.get_reference(phrase="node")}
violates this {INVARIANT.key.get_reference(phrase="invariant")}, the {TREE.key.get_reference(phrase="tree")} performs a
{TREE_ROTATION.key.get_reference(phrase="rotation")} to restore {BALANCED_BINARY_TREE.key.get_reference(phrase="balance")}. It
was the first such {BALANCED_BINARY_TREE.key.get_reference(phrase="self-balancing")} structure to be invented, named after its inventors Georgy Adelson-Velsky and Evgenii
Landis.

---

Insert the {ITEM.key.get_reference(phrase="elements")} "1", "2", and "3" in
{ORDER.key.get_reference(phrase="order")} into an AVL tree. After inserting "3",
the {NODE.key.get_reference(phrase="node")} "1" would have a left {SUBTREE.key.get_reference(phrase="subtree")} of
{TREE_HEIGHT.key.get_reference(phrase="height")} 0 and a right {SUBTREE.key.get_reference(phrase="subtree")} of
{TREE_HEIGHT.key.get_reference(phrase="height")} 2 - a difference of two, violating the
{BALANCED_BINARY_TREE.key.get_reference(phrase="balance")} rule. The {TREE.key.get_reference(phrase="tree")} {BALANCED_BINARY_TREE.key.get_reference(phrase="rebalances")} by performing a
{TREE_ROTATION.key.get_reference(phrase="rotation")} so that "2"
becomes the {ROOT.key.get_reference(phrase="root")} with "1" and "3" as its
{CHILD.key.get_reference(phrase="children")}, restoring the {TREE_HEIGHT.key.get_reference(phrase="height")}
difference to at
most one.

:::question
After an insertion, a {NODE.key.get_reference(phrase="node")} has a left {SUBTREE.key.get_reference(phrase="subtree")} of {TREE_HEIGHT.key.get_reference(phrase="height")} 3 and a right {SUBTREE.key.get_reference(phrase="subtree")} of {TREE_HEIGHT.key.get_reference(phrase="height")} 1. Does this satisfy the {BALANCED_BINARY_TREE.key.get_reference(phrase="balance")} rule?
- A) Yes, the difference is 1
- B) No, the difference is 2
- C) No, the difference is 3
- D) Yes, they are equal
Correct: B
:::
"""


AVL_TREE = _AVLTree(
    key=DefinitionKey(
        name="AVL tree",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("Adelson-Velsky and Landis tree",),
)
