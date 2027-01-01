from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.balanced_binary_tree import BALANCED_BINARY_TREE
from definit_db.data.field.mathematics.binary_search_tree import BINARY_SEARCH_TREE
from definit_db.data.field.mathematics.bound import BOUND
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.logarithm import LOGARITHM
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.path import PATH
from definit_db.data.field.mathematics.root import ROOT
from definit_db.data.field.mathematics.tree import TREE
from definit_db.data.field.mathematics.tree_height import TREE_HEIGHT
from definit_db.data.field.mathematics.worst_case import WORST_CASE


class _RedBlackTree(Definition):
    plain_mentions = (
        "arrangement",
        "passes",
        "type",
    )

    def _get_content(self) -> str:
        return f"""
A type of {BALANCED_BINARY_TREE.key.get_reference(phrase="self-balancing")} 
{BINARY_SEARCH_TREE.key.get_reference(phrase="binary search tree")}. The red-black tree is named after the colors 
used to represent the {NODE.key.get_reference(phrase="nodes")}. It maintains the following properties, which are
not themselves what make {OPERATION.key.get_reference(phrase="operations")} fast, but instead guarantee that the
{TREE.key.get_reference(phrase="tree")}'s {TREE_HEIGHT.key.get_reference(phrase="height")} stays low:


1. Each {NODE.key.get_reference(phrase="node")} is either red or black.

2. The {ROOT.key.get_reference(phrase="root")} {NODE.key.get_reference(phrase="node")} is always black.

3. Every empty {CHILD.key.get_reference(phrase="child")} position (where a {NODE.key.get_reference(phrase="node")} has
no left or right {CHILD.key.get_reference(phrase="child")}) is treated as black.

4. If a {NODE.key.get_reference(phrase="node")} is red, both of its {CHILD.key.get_reference(phrase="children")} are
black.

5. Every {PATH.key.get_reference(phrase="path")} from a {NODE.key.get_reference(phrase="node")} down to an empty
{CHILD.key.get_reference(phrase="child")} position passes through the
same number of black {NODE.key.get_reference(phrase="nodes")}.


Properties 4 and 5 together {BOUND.key.get_reference(phrase="bound")} the
{TREE_HEIGHT.key.get_reference(phrase="height")} of the
{TREE.key.get_reference(phrase="tree")}: since two red
{NODE.key.get_reference(phrase="nodes")} can
never appear in a row, no {PATH.key.get_reference(phrase="path")} can contain more red
{NODE.key.get_reference(phrase="nodes")} than black ones, so the longest possible
{PATH.key.get_reference(phrase="path")} is at most twice as long as the shortest. This keeps the
{TREE.key.get_reference(phrase="tree")}'s {TREE_HEIGHT.key.get_reference(phrase="height")}
proportional to the {LOGARITHM.key.get_reference(phrase="logarithm")} of the number of
{NODE.key.get_reference(phrase="nodes")}, no matter what {ORDER.key.get_reference(phrase="order")} values are
inserted or removed in — unlike a plain
{BINARY_SEARCH_TREE.key.get_reference(phrase="binary search tree")}, whose
{TREE_HEIGHT.key.get_reference(phrase="height")} can degrade to the
number of {NODE.key.get_reference(phrase="nodes")} in the
{WORST_CASE.key.get_reference(phrase="worst case")}. It is this logarithmic
{TREE_HEIGHT.key.get_reference(phrase="height")}, combined with the
{ORDER.key.get_reference(phrase="ordering")} that any
{BINARY_SEARCH_TREE.key.get_reference(phrase="binary search tree")} already provides, that makes search, insertion, and
deletion {EFFICIENCY.key.get_reference(phrase="efficient")}: each of these
{OPERATION.key.get_reference(phrase="operations")} walks at most one {PATH.key.get_reference(phrase="path")} from the
{ROOT.key.get_reference(phrase="root")} to an empty {CHILD.key.get_reference(phrase="child")} position, so their cost is
proportional to the {TREE_HEIGHT.key.get_reference(phrase="height")} rather than to the number of
{NODE.key.get_reference(phrase="nodes")} in the {TREE.key.get_reference(phrase="tree")}.

---

Inserting the values 10, 20, and 30 into an initially empty red-black tree could produce this arrangement:
{ROOT.key.get_reference(phrase="root node")} 20 (black), with left {CHILD.key.get_reference(phrase="child")} 10 (red)
and right {CHILD.key.get_reference(phrase="child")} 30 (red). The {ROOT.key.get_reference(phrase="root")} is black, and
both red {NODE.key.get_reference(phrase="nodes")} have only empty {CHILD.key.get_reference(phrase="child")} positions,
which count as black, so no red {NODE.key.get_reference(phrase="node")} has a red
{CHILD.key.get_reference(phrase="child")}. Every {PATH.key.get_reference(phrase="path")} from the
{ROOT.key.get_reference(phrase="root")} to an empty {CHILD.key.get_reference(phrase="child")} position passes through
exactly one black {NODE.key.get_reference(phrase="node")} — the {ROOT.key.get_reference(phrase="root")} itself — so the
black-{NODE.key.get_reference(phrase="node")} count is the same on every {PATH.key.get_reference(phrase="path")}, and
the {TREE.key.get_reference(phrase="tree")} satisfies all five properties.

:::question
A {NODE.key.get_reference(phrase="node")} in a red-black {TREE.key.get_reference(phrase="tree")} is red and has a red {CHILD.key.get_reference(phrase="child")}. Can this arrangement satisfy all five properties?
- A) Yes, if the {ROOT.key.get_reference(phrase="root")} is black
- B) No, a red {NODE.key.get_reference(phrase="node")} must have black {CHILD.key.get_reference(phrase="children")}
- C) Yes, if the {PATH.key.get_reference(phrase="path")} counts match
- D) No, the {ROOT.key.get_reference(phrase="root")} must be red
Correct: B
:::
"""


RED_BLACK_TREE = _RedBlackTree(
    key=DefinitionKey(
        name="red black tree",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["RB tree"],
)
