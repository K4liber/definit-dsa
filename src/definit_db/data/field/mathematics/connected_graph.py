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
A {GRAPH.key.get_reference(phrase="graph")} has {EDGE.key.get_reference(phrase="edges")} A-B and B-C, while {NODE.key.get_reference(phrase="node")} D is isolated. Is it a connected graph?
- A) Yes, every pair has a {PATH.key.get_reference(phrase="path")}
- B) No, D has no {PATH.key.get_reference(phrase="path")} to the others
- C) No, A and B are the same {NODE.key.get_reference(phrase="node")}
- D) Yes, every {NODE.key.get_reference(phrase="node")} has an {EDGE.key.get_reference(phrase="edge")}
Correct: B
:::
"""


CONNECTED_GRAPH = _ConnectedGraph(
    key=DefinitionKey(
        name="connected graph",
        field=FieldName.MATHEMATICS,
    )
)
