from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.graph.node import NODE
from definit_db.data.field.mathematics.definitions.tree.parent import PARENT


class _Child(Definition):
    forms = ("child nodes", "children")

    plain_mentions = ("branches",)

    def _get_content(self) -> str:
        return f"""
A child of a {NODE.key.get_reference(phrase="node")} is a
{NODE.key.get_reference(phrase="node")} that lies directly below it: a {NODE.key.get_reference(phrase="node")} whose
{PARENT.key.get_reference(phrase="parent")} is that {NODE.key.get_reference(phrase="node")}. A
{NODE.key.get_reference(phrase="node")} can have zero or more children, and every child is the child of exactly one
{NODE.key.get_reference(phrase="node")}.

---

Where "A" branches to "B" and "C", and "B" branches to "D", the children of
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
