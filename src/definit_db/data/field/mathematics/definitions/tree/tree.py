from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.graph.directed_acyclic_graph import DIRECTED_ACYCLIC_GRAPH
from definit_db.data.field.mathematics.definitions.graph.node import NODE
from definit_db.data.field.mathematics.definitions.tree.child import CHILD
from definit_db.data.field.mathematics.definitions.tree.parent import PARENT


class _Tree(Definition):
    plain_mentions = ("loop",)

    def _get_content(self) -> str:
        return f"""
A tree is a {DIRECTED_ACYCLIC_GRAPH.key.get_reference(phrase="directed acyclic graph")} with the restriction that 
a {CHILD.key.get_reference(phrase="child")} can only have one {PARENT.key.get_reference(phrase="parent")}. Each
{NODE.key.get_reference(phrase="node")} can have zero or more {CHILD.key.get_reference(phrase="child nodes")}.

---

Arrange family members as {NODE.key.get_reference(phrase="nodes")}: "A" is the
{PARENT.key.get_reference(phrase="parent")} of "B" and "C", 
and "B" is the {PARENT.key.get_reference(phrase="parent")} of "D". Every member has exactly one
{PARENT.key.get_reference(phrase="parent")} (except "A", which has none), and no 
arrows ever loop back, so this {DIRECTED_ACYCLIC_GRAPH.key.get_reference(phrase="directed acyclic graph")} 
is a tree.
"""


TREE = _Tree(
    key=DefinitionKey(
        name="tree",
        field=FieldName.MATHEMATICS,
    )
)
