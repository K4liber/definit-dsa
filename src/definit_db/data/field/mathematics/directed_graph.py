from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.label import LABEL
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.order import ORDER


class _DirectedGraph(Definition):
    forms = (
        "directed",
        "undirected",
        "direct",
    )

    plain_mentions = ("meaning",)

    def _get_content(self) -> str:
        return f"""
A directed graph is a {GRAPH.key.get_reference(phrase="graph")} in which the {EDGE.key.get_reference(phrase="edges")}
have a direction. Each {EDGE.key.get_reference(phrase="edge")} connects an {ORDER.key.get_reference(phrase="ordered")} pair of
{NODE.key.get_reference(phrase="nodes")}, meaning that the connection goes from one
{NODE.key.get_reference(phrase="node")} to another in a
specific direction.

---

Picture cities "A" and "B" as {NODE.key.get_reference(phrase="nodes")} joined by a one-way street. 
The {EDGE.key.get_reference(phrase="edge")} "A→B" lets you travel from "A" to "B" but not back. 
A {GRAPH.key.get_reference(phrase="graph")} built from such one-way connections is a directed graph.

:::question
An {EDGE.key.get_reference(phrase="edge")} A→B allows travel from A to B but not back. Is the {GRAPH.key.get_reference(phrase="graph")} directed?
- A) Yes, its {EDGE.key.get_reference(phrase="edges")} have direction
- B) No, because it has no {EDGE.key.get_reference(phrase="edges")}
- C) No, because both directions are allowed
- D) No, because the {NODE.key.get_reference(phrase="nodes")} are missing
Correct: A
:::
"""


DIRECTED_GRAPH = _DirectedGraph(
    key=DefinitionKey(
        name="directed_graph",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("digraph",),
)
