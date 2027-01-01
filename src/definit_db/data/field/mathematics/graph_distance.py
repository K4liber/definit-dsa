from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.metric import METRIC
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.path import PATH


class _GraphDistance(Definition):
    plain_mentions = ("direct",)

    def _get_content(self) -> str:
        return f"""
A {METRIC.key.get_reference(phrase="measure")} of the shortest {PATH.key.get_reference(phrase="path")} between two 
{NODE.key.get_reference(phrase="nodes")} in a {GRAPH.key.get_reference(phrase="graph")}.

---

Take a {GRAPH.key.get_reference(phrase="graph")} of cities "A", "B", and "C" with the
{EDGE.key.get_reference(phrase="edges")} "A-B", "B-C", and "A-C". The {PATH.key.get_reference(phrase="path")} A-B-C uses
two {EDGE.key.get_reference(phrase="edges")}, but the direct {EDGE.key.get_reference(phrase="edge")} "A-C" uses one. The
graph distance between {NODE.key.get_reference(phrase="nodes")} "A" and "C" is therefore 1, the length of the shortest
{PATH.key.get_reference(phrase="path")}.

:::question
In a {GRAPH.key.get_reference(phrase="graph")} with {EDGE.key.get_reference(phrase="edges")} A-B, B-C, C-D, what is the graph distance between {NODE.key.get_reference(phrase="nodes")} A and D?
- A) 1
- B) 2
- C) 3
- D) 4
Correct: C
:::
"""


GRAPH_DISTANCE = _GraphDistance(
    key=DefinitionKey(
        name="graph_distance",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("shortest path distance", "geodesic distance"),
)
