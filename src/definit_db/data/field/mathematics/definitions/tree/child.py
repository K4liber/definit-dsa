from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.graph.node import NODE
from definit_db.data.field.mathematics.definitions.tree.parent import PARENT
from definit_db.data.field.mathematics.definitions.tree.root import ROOT
from definit_db.data.field.mathematics.definitions.tree.tree import TREE


class _Child(Definition):
    def _get_content(self) -> str:
        return f"""
In a {TREE.key.get_reference(phrase="tree")}, a child of a {NODE.key.get_reference(phrase="node")} is a
{NODE.key.get_reference(phrase="node")} that lies directly below it: a {NODE.key.get_reference(phrase="node")} whose
{PARENT.key.get_reference(phrase="parent")} is that {NODE.key.get_reference(phrase="node")}. A
{NODE.key.get_reference(phrase="node")} can have zero or more children, and every
{NODE.key.get_reference(phrase="node")} except the {ROOT.key.get_reference(phrase="root")} is a child of exactly one
{NODE.key.get_reference(phrase="node")}.

---

In a {TREE.key.get_reference(phrase="tree")} where "A" branches to "B" and "C", and "B" branches to "D", the children of
"A" are "B" and "C", the children of "B" consist of the single {NODE.key.get_reference(phrase="node")} "D", and "C" has
no children.
"""


CHILD = _Child(
    key=DefinitionKey(
        name="child",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["child node"],
)
