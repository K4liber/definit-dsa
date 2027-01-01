from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data_structure import DATA_STRUCTURE
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.partitioning import PARTITIONING
from definit_db.data.field.mathematics.point import POINT
from definit_db.data.field.mathematics.recursion import RECURSION
from definit_db.data.field.mathematics.root import ROOT
from definit_db.data.field.mathematics.space import SPACE
from definit_db.data.field.mathematics.tree import TREE


class _Quadtree(Definition):
    plain_mentions = ("limit",)

    def _get_content(self) -> str:
        return f"""
A quadtree is a {TREE.key.get_reference(phrase="tree")} {DATA_STRUCTURE.key.get_reference(phrase="data structure")}
used for
{RECURSION.key.get_reference(phrase="recursive")} {PARTITIONING.key.get_reference(phrase="partitioning")} of a
two-dimensional {SPACE.key.get_reference(phrase="space")}. Each internal {NODE.key.get_reference(phrase="node")}
represents a region and has four {CHILD.key.get_reference(phrase="children")} corresponding to four subregions.

---

A 2D area containing several {POINT.key.get_reference(phrase="points")} can be organized into a quadtree: the {ROOT.key.get_reference(phrase="root")}
{NODE.key.get_reference(phrase="node")}
represents the whole area. Whenever a region holds more {POINT.key.get_reference(phrase="points")} than a chosen limit, it is split into four equal
parts — northwest, northeast, southwest, and southeast — each becoming a
{CHILD.key.get_reference(phrase="child node")}, and the split repeats within any
{CHILD.key.get_reference(phrase="child")} that still holds too many {POINT.key.get_reference(phrase="points")}. A search for {POINT.key.get_reference(phrase="points")} near a given location
can then skip entire regions that do not overlap the search area, instead of
checking every {POINT.key.get_reference(phrase="point")} individually.

:::question
A region with too many {POINT.key.get_reference(phrase="points")} is split into northwest, northeast, southwest, and southeast, and each {CHILD.key.get_reference(phrase="child")} with too many {POINT.key.get_reference(phrase="points")} is split again. Which option describes this approach?
- A) By putting every {POINT.key.get_reference(phrase="point")} in one {NODE.key.get_reference(phrase="node")}
- B) By giving every {NODE.key.get_reference(phrase="node")} two {CHILD.key.get_reference(phrase="children")}
- C) By a single {LIST.key.get_reference(phrase="list")}
- D) By {RECURSION.key.get_reference(phrase="recursive")} {PARTITIONING.key.get_reference(phrase="partitioning")}: each internal {NODE.key.get_reference(phrase="node")} represents a region and has four {CHILD.key.get_reference(phrase="children")} for four subregions
Correct: D
:::
"""


QUADTREE = _Quadtree(
    key=DefinitionKey(
        name="quadtree",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["quad-tree", "Q-tree"],
)
