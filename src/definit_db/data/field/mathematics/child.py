from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.parent import PARENT


class _Child(Definition):
    forms = ("child nodes", "children")

    plain_mentions = ("branches",)

    def _get_content(self) -> str:
        return f"""
A child of a {NODE.key.get_reference(phrase="node")} in a {GRAPH.key.get_reference(phrase="graph")} is a
{NODE.key.get_reference(phrase="node")} that lies directly below it: that {NODE.key.get_reference(phrase="node")} is a
{PARENT.key.get_reference(phrase="parent")} of it. A {NODE.key.get_reference(phrase="node")} can have zero or more
children, and a child can have one or more {PARENT.key.get_reference(phrase="parent")}
{NODE.key.get_reference(phrase="nodes")} in a general {GRAPH.key.get_reference(phrase="graph")}.

---

Where "A" branches to "B" and "C", and "B" branches to "D", the children of
"A" are "B" and "C", the children of "B" consist of the single {NODE.key.get_reference(phrase="node")} "D", and "C" has
no children.

:::question
Where W branches to X and Y, and Y branches to Z, what are the children of W?
- A) X only
- B) X and Y
- C) X, Y, and Z
- D) Z only
Correct: B
:::
"""


CHILD = _Child(
    key=DefinitionKey(
        name="child",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["child node"],
)
