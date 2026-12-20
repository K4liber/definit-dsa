from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.uniqueness import UNIQUENESS
from definit_db.data.field.mathematics.definitions.graph.edge import EDGE
from definit_db.data.field.mathematics.definitions.graph.graph import GRAPH
from definit_db.data.field.mathematics.definitions.graph.node import NODE


class _Parent(Definition):
    plain_mentions = ("branches",)

    def _get_content(self) -> str:
        return f"""
The parent of a {NODE.key.get_reference(phrase="node")} is the
{UNIQUENESS.key.get_reference(phrase="unique")} {NODE.key.get_reference(phrase="node")} that lies directly above it: the
single {NODE.key.get_reference(phrase="node")} from which it can be reached by following exactly one
{EDGE.key.get_reference(phrase="edge")} upward. Each
{NODE.key.get_reference(phrase="node")} has at most one parent, and a {NODE.key.get_reference(phrase="node")} can also
have no parent at all.

---

In a {GRAPH.key.get_reference(phrase="graph")} where "A" branches to "B" and "C", and "B" branches to "D", the
parent of "D" is "B", the parent of "B" is "A", and the parent of "C" is also "A". "A" itself has no parent.
"""


PARENT = _Parent(
    key=DefinitionKey(
        name="parent",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["parent node"],
)
