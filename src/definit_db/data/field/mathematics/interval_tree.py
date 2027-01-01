from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.key import KEY
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.balanced_binary_tree import BALANCED_BINARY_TREE
from definit_db.data.field.mathematics.binary_search_tree import BINARY_SEARCH_TREE
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.interval import INTERVAL
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.point import POINT
from definit_db.data.field.mathematics.root import ROOT
from definit_db.data.field.mathematics.subtree import SUBTREE
from definit_db.data.field.mathematics.tree import TREE


class _IntervalTree(Definition):
    plain_mentions = ("type",)

    def _get_content(self) -> str:
        return f"""
A type of {BINARY_SEARCH_TREE.key.get_reference(phrase="binary search tree")} that {STORAGE.key.get_reference(phrase="stores")}
{INTERVAL.key.get_reference(phrase="intervals")} as its {KEY.key.get_reference(phrase="keys")}, {ORDER.key.get_reference(phrase="ordered")} by each
{INTERVAL.key.get_reference(phrase="interval")}'s start {POINT.key.get_reference(phrase="point")}. Each {NODE.key.get_reference(phrase="node")} is
additionally annotated with the largest end {POINT.key.get_reference(phrase="point")} found anywhere in its
{SUBTREE.key.get_reference(phrase="subtree")}, which lets a search skip over
{SUBTREE.key.get_reference(phrase="subtrees")}
that cannot possibly contain an overlap. The {TREE.key.get_reference(phrase="tree")} is kept
{BALANCED_BINARY_TREE.key.get_reference(phrase="balanced")} to
guarantee {EFFICIENCY.key.get_reference(phrase="efficient")} search
{OPERATION.key.get_reference(phrase="operations")}.

---

{STORAGE.key.get_reference(phrase="Storing")} the {INTERVAL.key.get_reference(phrase="intervals")} [1, 5], [3, 8], [10, 15], and [20, 25] in an interval tree,
{ORDER.key.get_reference(phrase="ordered")} by start {POINT.key.get_reference(phrase="point")}, could produce a {TREE.key.get_reference(phrase="tree")} whose
{ROOT.key.get_reference(phrase="root")} is [10, 15] ({SUBTREE.key.get_reference(phrase="subtree")}
annotation 25), with [3, 8] ({SUBTREE.key.get_reference(phrase="subtree")} annotation 8) as its left
{CHILD.key.get_reference(phrase="child")} and [20, 25]
({SUBTREE.key.get_reference(phrase="subtree")} annotation 25) as its right
{CHILD.key.get_reference(phrase="child")}; [1, 5] ({SUBTREE.key.get_reference(phrase="subtree")} annotation 5) is in
turn
the left {CHILD.key.get_reference(phrase="child")} of [3, 8].

A search for an {INTERVAL.key.get_reference(phrase="interval")} overlapping the {POINT.key.get_reference(phrase="point")} 9 starts at the
{ROOT.key.get_reference(phrase="root")} [10, 15]: 9
does not fall inside [10, 15], so the search must pick a {CHILD.key.get_reference(phrase="child")} to continue into.
Since the left {CHILD.key.get_reference(phrase="child")}'s annotation (8) is less than 9, no
{INTERVAL.key.get_reference(phrase="interval")} anywhere in the left {SUBTREE.key.get_reference(phrase="subtree")} —
[3, 8] or [1, 5] — can possibly reach as
far as 9, so that whole {SUBTREE.key.get_reference(phrase="subtree")} is skipped without being visited. The search
continues into the right
{CHILD.key.get_reference(phrase="child")} [20, 25], which also does not contain 9 and has no
{CHILD.key.get_reference(phrase="children")} left to check, so it correctly concludes that no {STORAGE.key.get_reference(phrase="stored")}
{INTERVAL.key.get_reference(phrase="interval")} overlaps 9.

:::question
What does an interval tree {STORAGE.key.get_reference(phrase="store")} as its {KEY.key.get_reference(phrase="keys")}?
- A) Single numbers only
- B) {OPERATION.key.get_reference(phrase="Operations")} on {INTERVAL.key.get_reference(phrase="intervals")}
- C) {INTERVAL.key.get_reference(phrase="Intervals")}, {ORDER.key.get_reference(phrase="ordered")} by each {INTERVAL.key.get_reference(phrase="interval")}'s start {POINT.key.get_reference(phrase="point")}
- D) {EDGE.key.get_reference(phrase="Edges")}
Correct: C
:::
"""


INTERVAL_TREE = _IntervalTree(
    key=DefinitionKey(
        name="interval_tree",
        field=FieldName.MATHEMATICS,
    )
)
