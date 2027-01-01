from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.node import NODE


class _DenseGraph(Definition):
    forms = ("dense", "dense graphs")

    def _get_content(self) -> str:
        return f"""
A {GRAPH.key.get_reference(phrase="graph")} is dense when it contains a large fraction of the possible
{EDGE.key.get_reference(phrase="edges")} between its {NODE.key.get_reference(phrase="nodes")}.

---

With four {NODE.key.get_reference(phrase="nodes")}, at most one {EDGE.key.get_reference(phrase="edge")} per pair
and no {EDGE.key.get_reference(phrase="edge")} from a {NODE.key.get_reference(phrase="node")} to itself, five of
the six possible pairs are connected in a dense example.

:::question
A {GRAPH.key.get_reference(phrase="graph")} has five {NODE.key.get_reference(phrase="nodes")} and eight of the ten possible {EDGE.key.get_reference(phrase="edges")} between different pairs. Which option best classifies it?
- A) When it contains no {EDGE.key.get_reference(phrase="edges")}
- B) When it contains a large fraction of the possible {EDGE.key.get_reference(phrase="edges")} between its {NODE.key.get_reference(phrase="nodes")}
- C) When every {NODE.key.get_reference(phrase="node")} has exactly one {EDGE.key.get_reference(phrase="edge")}
- D) When its {NODE.key.get_reference(phrase="nodes")} are cities
Correct: B
:::
"""


DENSE_GRAPH = _DenseGraph(
    key=DefinitionKey(name="dense graph", field=FieldName.MATHEMATICS),
)
