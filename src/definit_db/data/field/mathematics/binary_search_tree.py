from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.key import KEY
from definit_db.data.field.mathematics.binary_tree import BINARY_TREE
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.root import ROOT
from definit_db.data.field.mathematics.sorting import SORTING
from definit_db.data.field.mathematics.subtree import SUBTREE


class _BinarySearchTree(Definition):
    def _get_content(self) -> str:
        return f"""
A {BINARY_TREE.key.get_reference(phrase="binary tree")} in which the {NODE.key.get_reference(phrase="nodes")} are kept
in {SORTING.key.get_reference(phrase="sorted")} {ORDER.key.get_reference(phrase="order")}: for every
{NODE.key.get_reference(phrase="node")}, every {KEY.key.get_reference(phrase="key")} in its left
{SUBTREE.key.get_reference(phrase="subtree")} is
smaller than the
{NODE.key.get_reference(phrase="node")}'s {KEY.key.get_reference(phrase="key")}, and every
{KEY.key.get_reference(phrase="key")} in its right
{SUBTREE.key.get_reference(phrase="subtree")} is larger. This {ORDER.key.get_reference(phrase="ordering")} lets a
search
for a {KEY.key.get_reference(phrase="key")} proceed by repeatedly moving left or right.

---

Consider a binary search tree whose {ROOT.key.get_reference(phrase="root")} {NODE.key.get_reference(phrase="node")}
holds the {KEY.key.get_reference(phrase="key")} "8", with left
{CHILD.key.get_reference(phrase="child")} "3" and right {CHILD.key.get_reference(phrase="child")} "10". To find "3",
start at the {ROOT.key.get_reference(phrase="root")}: since "3" < "8", move to the left
{CHILD.key.get_reference(phrase="child")} and find it. Every {KEY.key.get_reference(phrase="key")} in
the left {SUBTREE.key.get_reference(phrase="subtree")} ("3") is smaller than "8", and every
{KEY.key.get_reference(phrase="key")} in the right
{SUBTREE.key.get_reference(phrase="subtree")} ("10") is larger, satisfying
the {ORDER.key.get_reference(phrase="ordering")} property.

:::question
In a {BINARY_TREE.key.get_reference(phrase="binary tree")} kept in {SORTING.key.get_reference(phrase="sorted")} {ORDER.key.get_reference(phrase="order")}, where does every {KEY.key.get_reference(phrase="key")} in a {NODE.key.get_reference(phrase="node")}'s left {SUBTREE.key.get_reference(phrase="subtree")} fall relative to the {NODE.key.get_reference(phrase="node")}'s {KEY.key.get_reference(phrase="key")}?
- A) Larger than the {NODE.key.get_reference(phrase="node")}'s {KEY.key.get_reference(phrase="key")}
- B) Equal to the {NODE.key.get_reference(phrase="node")}'s {KEY.key.get_reference(phrase="key")}
- C) Smaller than the {NODE.key.get_reference(phrase="node")}'s {KEY.key.get_reference(phrase="key")}
- D) Unrelated
Correct: C
:::
"""


BINARY_SEARCH_TREE = _BinarySearchTree(
    key=DefinitionKey(
        name="binary_search_tree",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("BST",),
)
