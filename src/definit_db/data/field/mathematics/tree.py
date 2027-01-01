from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.child import CHILD
from definit_db.data.field.mathematics.connected_graph import CONNECTED_GRAPH
from definit_db.data.field.mathematics.cycle import CYCLE
from definit_db.data.field.mathematics.directed_acyclic_graph import DIRECTED_ACYCLIC_GRAPH
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.parent import PARENT


class _Tree(Definition):
    plain_mentions = ("loop",)

    def _get_content(self) -> str:
        return f"""
A tree is a {CONNECTED_GRAPH.key.get_reference(phrase="connected")}
{DIRECTED_ACYCLIC_GRAPH.key.get_reference(phrase="directed acyclic graph")} with exactly one
{NODE.key.get_reference(phrase="node")} that has no {PARENT.key.get_reference(phrase="parent")} and at most one
{PARENT.key.get_reference(phrase="parent")} for each {CHILD.key.get_reference(phrase="child")}. Each
{NODE.key.get_reference(phrase="node")} can have zero or more {CHILD.key.get_reference(phrase="child nodes")}.

---

Arrange family members as {NODE.key.get_reference(phrase="nodes")}: "A" is the
{PARENT.key.get_reference(phrase="parent")} of "B" and "C", 
and "B" is the {PARENT.key.get_reference(phrase="parent")} of "D". Every member has exactly one
{PARENT.key.get_reference(phrase="parent")} (except "A", which has none), and no 
arrows ever loop back. All members are connected through these arrows, so this
{DIRECTED_ACYCLIC_GRAPH.key.get_reference(phrase="directed acyclic graph")} is a tree.

:::question
{NODE.key.get_reference(phrase="Node")} B has {PARENT.key.get_reference(phrase="parent")} A and another {PARENT.key.get_reference(phrase="parent")} C in a {DIRECTED_ACYCLIC_GRAPH.key.get_reference(phrase="directed acyclic graph")}. Which tree restriction does this break?
- A) A {CHILD.key.get_reference(phrase="child")} can only have one {PARENT.key.get_reference(phrase="parent")}, while each {NODE.key.get_reference(phrase="node")} can have zero or more {CHILD.key.get_reference(phrase="child nodes")}
- B) Every {NODE.key.get_reference(phrase="node")} must have at least two {CHILD.key.get_reference(phrase="children")}
- C) The {GRAPH.key.get_reference(phrase="graph")} must contain a {CYCLE.key.get_reference(phrase="cycle")}
- D) Every {NODE.key.get_reference(phrase="node")} must have no {PARENT.key.get_reference(phrase="parent")}
Correct: A
:::
"""


TREE = _Tree(
    key=DefinitionKey(
        name="tree",
        field=FieldName.MATHEMATICS,
    )
)
