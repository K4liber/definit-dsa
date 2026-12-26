from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.order import ORDER
from definit_db.data.field.mathematics.definitions.graph.node import NODE
from definit_db.data.field.mathematics.definitions.tree.balanced_binary_tree import BALANCED_BINARY_TREE
from definit_db.data.field.mathematics.definitions.tree.binary_search_tree import BINARY_SEARCH_TREE
from definit_db.data.field.mathematics.definitions.tree.child import CHILD
from definit_db.data.field.mathematics.definitions.tree.root import ROOT
from definit_db.data.field.mathematics.definitions.tree.subtree import SUBTREE
from definit_db.data.field.mathematics.definitions.tree.tree_height import TREE_HEIGHT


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
"""


HEIGHT_BALANCED_BINARY_SEARCH_TREE = _HeightBalancedBinarySearchTree(
    key=DefinitionKey(
        name="height-balanced_binary_search_tree",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("self-balancing BST", "balanced BST"),
)
