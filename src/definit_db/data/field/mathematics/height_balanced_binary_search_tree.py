from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.key import KEY
from definit_db.data.field.mathematics.balanced_binary_tree import BALANCED_BINARY_TREE
from definit_db.data.field.mathematics.binary_search_tree import BINARY_SEARCH_TREE
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.leaf import LEAF
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.root import ROOT
from definit_db.data.field.mathematics.subtree import SUBTREE
from definit_db.data.field.mathematics.tree_height import TREE_HEIGHT


class _HeightBalancedBinarySearchTree(Definition):
    def _get_content(self) -> str:
        return f"""
A height-balanced binary search tree is a {BINARY_SEARCH_TREE.key.get_reference(phrase="binary search tree")} 
that satisfies the {BALANCED_BINARY_TREE.key.get_reference(phrase="balanced binary tree")} property: for every 
{NODE.key.get_reference(phrase="node")}, the {TREE_HEIGHT.key.get_reference(phrase="heights")} of the left and right
{SUBTREE.key.get_reference(phrase="subtrees")} differ by at most one.

---

Consider a {BINARY_SEARCH_TREE.key.get_reference(phrase="binary search tree")} whose
{ROOT.key.get_reference(phrase="root")}
{NODE.key.get_reference(phrase="node")} holds "8", with left {CHILD.key.get_reference(phrase="child")} "3" and right
{CHILD.key.get_reference(phrase="child")} "10". The search {ORDER.key.get_reference(phrase="ordering")} holds ("3" <
"8" < "10"), and the left and right
{SUBTREE.key.get_reference(phrase="subtrees")} of every {NODE.key.get_reference(phrase="node")} differ in
{TREE_HEIGHT.key.get_reference(phrase="height")} by at
most one (here both have {TREE_HEIGHT.key.get_reference(phrase="height")} 0), so the
{BALANCED_BINARY_TREE.key.get_reference(phrase="balance")} property is met.
It is therefore a height-balanced
binary search tree.

:::question
A {BINARY_SEARCH_TREE.key.get_reference(phrase="binary search tree")} has a {NODE.key.get_reference(phrase="node")} whose left {SUBTREE.key.get_reference(phrase="subtree")} has {TREE_HEIGHT.key.get_reference(phrase="height")} 2 and whose right {SUBTREE.key.get_reference(phrase="subtree")} has {TREE_HEIGHT.key.get_reference(phrase="height")} 1. Does it satisfy the {BALANCED_BINARY_TREE.key.get_reference(phrase="balance")} property?
- A) Yes, the difference is 1
- B) No, the difference is 1
- C) No, the difference is 2
- D) Yes, they are equal
Correct: A
:::
"""


HEIGHT_BALANCED_BINARY_SEARCH_TREE = _HeightBalancedBinarySearchTree(
    key=DefinitionKey(
        name="height-balanced_binary_search_tree",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("self-balancing BST", "balanced BST"),
)
