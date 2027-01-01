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
What makes a {GRAPH.key.get_reference(phrase="graph")} a directed graph?
- A) Its {EDGE.key.get_reference(phrase="edges")} have a direction: each {EDGE.key.get_reference(phrase="edge")} connects an {ORDER.key.get_reference(phrase="ordered")} pair of {NODE.key.get_reference(phrase="nodes")}, as a one-way street from "A" to "B"
- B) It has no {EDGE.key.get_reference(phrase="edges")}
- C) All its {EDGE.key.get_reference(phrase="edges")} can be traveled in both directions
- D) Its {NODE.key.get_reference(phrase="nodes")} have no {LABEL.key.get_reference(phrase="labels")}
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
