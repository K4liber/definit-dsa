from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.label import LABEL
from definit_db.data.field.mathematics.metric import METRIC
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.relation import RELATION
from definit_db.data.field.mathematics.weight import WEIGHT


class _WeightedGraph(Definition):
    forms = ("weighted graphs",)

    plain_mentions = ("called",)

    def _get_content(self) -> str:
        return f"""
A {GRAPH.key.get_reference()} in which each {EDGE.key.get_reference()} has an associated
numerical value called a {WEIGHT.key.get_reference(phrase="weight")}. The
{WEIGHT.key.get_reference(phrase="weight")} typically represents a cost, distance,
capacity, or other {METRIC.key.get_reference()} attached to the connection between the two
{NODE.key.get_reference(phrase="nodes")}. Weighted graphs are useful whenever the
{RELATION.key.get_reference("relationship")} between {NODE.key.get_reference(phrase="nodes")} has varying significance
or cost.

---

Take a {GRAPH.key.get_reference()} of cities "A", "B", and "C" with the 
{EDGE.key.get_reference(phrase="edges")} "A-B" and "B-C". {LABEL.key.get_reference(phrase="Label")} "A-B" with the 
number 5 and "B-C" with 3 to represent the kilometers between the
{NODE.key.get_reference(phrase="nodes")}. These {WEIGHT.key.get_reference(phrase="weights")} make it a weighted
graph, so traveling A-B-C costs 
5 + 3 = 8 kilometers.

:::question
{EDGE.key.get_reference(phrase="Edges")} A-B and B-C are {LABEL.key.get_reference(phrase="labeled")} 4 and 6 to represent distances. Which option explains what makes this {GRAPH.key.get_reference(phrase="graph")} {WEIGHT.key.get_reference(phrase="weighted")}?
- A) Its {NODE.key.get_reference(phrase="nodes")} have numerical names
- B) Each {EDGE.key.get_reference(phrase="edge")} has an associated numerical value called a {WEIGHT.key.get_reference(phrase="weight")}, here representing a distance
- C) It has no {EDGE.key.get_reference(phrase="edges")}
- D) Traveling A-B-C costs 5 × 3 kilometers
Correct: B
:::
"""


WEIGHTED_GRAPH = _WeightedGraph(DefinitionKey(name="weighted graph", field=FieldName.MATHEMATICS))
