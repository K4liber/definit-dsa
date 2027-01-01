from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data_structure import DATA_STRUCTURE
from definit_db.data.field.computer_science.key import KEY
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.balanced_binary_tree import BALANCED_BINARY_TREE
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.interval import INTERVAL
from definit_db.data.field.mathematics.leaf import LEAF
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.node_depth import NODE_DEPTH
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.partitioning import PARTITIONING
from definit_db.data.field.mathematics.root import ROOT
from definit_db.data.field.mathematics.sorting import SORTING
from definit_db.data.field.mathematics.subtree import SUBTREE
from definit_db.data.field.mathematics.tree import TREE


class _BTree(Definition):
    def _get_content(self) -> str:
        return f"""
A {BALANCED_BINARY_TREE.key.get_reference(phrase="self-balancing")} {TREE.key.get_reference(phrase="tree")} {DATA_STRUCTURE.key.get_reference(phrase="data structure")} 
in which each 
{NODE.key.get_reference(phrase="node")} can hold multiple {KEY.key.get_reference(phrase="keys")}, kept in
{SORTING.key.get_reference(phrase="sorted")}
{ORDER.key.get_reference(phrase="order")}, and have multiple
{CHILD.key.get_reference(phrase="children")}. The {KEY.key.get_reference(phrase="keys")} of a
{NODE.key.get_reference(phrase="node")}
{PARTITIONING.key.get_reference(phrase="partition")} the values {STORAGE.key.get_reference(phrase="stored")} in its {CHILD.key.get_reference(phrase="child")}
{SUBTREE.key.get_reference(phrase="subtrees")}, so that every {KEY.key.get_reference(phrase="key")} in a given
{SUBTREE.key.get_reference(phrase="subtree")} falls within the {INTERVAL.key.get_reference(phrase="range")} marked
by the surrounding {KEY.key.get_reference(phrase="keys")}. All
{LEAF.key.get_reference(phrase="leaves")} are kept at the same {NODE_DEPTH.key.get_reference(phrase="depth")}.

---

Consider a B-tree whose {ROOT.key.get_reference(phrase="root")} {NODE.key.get_reference(phrase="node")} holds the
two {KEY.key.get_reference(phrase="keys")} "10" and "20" and has three
{CHILD.key.get_reference(phrase="children")}. Its left {CHILD.key.get_reference(phrase="child")}
{SUBTREE.key.get_reference(phrase="subtree")} holds {KEY.key.get_reference(phrase="keys")} less than "10" (such as
"5"), its middle
{CHILD.key.get_reference(phrase="child")} holds {KEY.key.get_reference(phrase="keys")} between "10" and "20" (such as
"15"), and its right
{CHILD.key.get_reference(phrase="child")} holds {KEY.key.get_reference(phrase="keys")} greater than "20" (such as
"25"). All three
{CHILD.key.get_reference(phrase="child")} {LEAF.key.get_reference(phrase="leaves")} sit at the same
{NODE_DEPTH.key.get_reference(phrase="depth")}.

:::question
A B-tree {ROOT.key.get_reference(phrase="root")} holds {KEY.key.get_reference(phrase="keys")} 30 and 60. Its left {SUBTREE.key.get_reference(phrase="subtree")} holds values below 30, its middle {SUBTREE.key.get_reference(phrase="subtree")} values from 30 to 60, and its right {SUBTREE.key.get_reference(phrase="subtree")} values above 60. Which {SUBTREE.key.get_reference(phrase="subtree")} contains 45?
- A) The left {SUBTREE.key.get_reference(phrase="subtree")}
- B) The middle {SUBTREE.key.get_reference(phrase="subtree")}
- C) The right {SUBTREE.key.get_reference(phrase="subtree")}
- D) No {SUBTREE.key.get_reference(phrase="subtree")}
Correct: B
:::
"""


B_TREE = _BTree(
    key=DefinitionKey(
        name="b_tree",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("B-tree",),
)
