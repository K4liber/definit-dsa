from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.path import PATH


class _ConnectedGraph(Definition):
    def _get_content(self) -> str:
        return f"""
A {GRAPH.key.get_reference()} in which every pair of 
{NODE.key.get_reference(phrase="nodes")} is connected by a {PATH.key.get_reference(phrase="path")}.

---

Consider a {GRAPH.key.get_reference()} of cities "A", "B", and "C" with the 
{EDGE.key.get_reference(phrase="edges")} "A-B" and "B-C". Every pair of 
{NODE.key.get_reference(phrase="nodes")} can be reached from any other: "A" reaches "C" through the 
{PATH.key.get_reference(phrase="path")} A-B-C. Because no city is isolated, this is a connected graph.

:::question
In this example, why is this a connected {GRAPH.key.get_reference(phrase="graph")}?
- A) Because some pair of {NODE.key.get_reference(phrase="nodes")} has no {PATH.key.get_reference(phrase="path")} between them
- B) Because every {NODE.key.get_reference(phrase="node")} is isolated
- C) Because every pair of {NODE.key.get_reference(phrase="nodes")} is connected by a {PATH.key.get_reference(phrase="path")}: "A" reaches "C" through the {PATH.key.get_reference(phrase="path")} A-B-C
- D) Because it has no {EDGE.key.get_reference(phrase="edges")}
Correct: C
:::
"""


CONNECTED_GRAPH = _ConnectedGraph(
    key=DefinitionKey(
        name="connected graph",
        field=FieldName.MATHEMATICS,
    )
)
