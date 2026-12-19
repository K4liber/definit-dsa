from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.partitioning import PARTITIONING
from definit_db.data.field.mathematics.definitions.fundamental.quadrant import QUADRANT
from definit_db.data.field.mathematics.definitions.graph.node import NODE
from definit_db.data.field.mathematics.definitions.problem.problem_space import PROBLEM_SPACE
from definit_db.data.field.mathematics.definitions.problem.recursion import RECURSION
from definit_db.data.field.mathematics.definitions.tree.child import CHILD
from definit_db.data.field.mathematics.definitions.tree.root import ROOT
from definit_db.data.field.mathematics.definitions.tree.tree import TREE


class _Quadtree(Definition):
    def _get_content(self) -> str:
        return f"""
A quadtree is a {TREE.key.get_reference(phrase="tree")} data structure used for
{RECURSION.key.get_reference(phrase="recursive")} {PARTITIONING.key.get_reference(phrase="partitioning")} of a
two-dimensional {PROBLEM_SPACE.key.get_reference(phrase="space")}. Each internal {NODE.key.get_reference(phrase="node")}
represents a region and has four {CHILD.key.get_reference(phrase="children")} corresponding to four subregions, often
called {QUADRANT.key.get_reference(phrase="quadrants")}.

---

A 2D area containing several points can be organized into a quadtree: the {ROOT.key.get_reference(phrase="root")}
{NODE.key.get_reference(phrase="node")}
represents the whole area. Whenever a region holds more points than a chosen limit, it is split into four equal
{QUADRANT.key.get_reference(phrase="quadrants")} — northwest, northeast, southwest, and southeast — each becoming a
{CHILD.key.get_reference(phrase="child node")}, and the split repeats within any
{CHILD.key.get_reference(phrase="child")} that still holds too many points. A search for points near a given location
can then skip entire {QUADRANT.key.get_reference(phrase="quadrants")} that do not overlap the search area, instead of
checking every point individually.
"""


QUADTREE = _Quadtree(
    key=DefinitionKey(
        name="quadtree",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["quad-tree", "Q-tree"],
)
