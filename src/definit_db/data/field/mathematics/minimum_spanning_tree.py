from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.connected_graph import CONNECTED_GRAPH
from definit_db.data.field.mathematics.directed_graph import DIRECTED_GRAPH
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.subset import SUBSET
from definit_db.data.field.mathematics.tree import TREE
from definit_db.data.field.mathematics.weight import WEIGHT
from definit_db.data.field.mathematics.weighted_graph import WEIGHTED_GRAPH


class _MinimumSpanningTree(Definition):
    def _get_content(self) -> str:
        return f"""
A {TREE.key.get_reference(phrase="tree")} that connects all the {NODE.key.get_reference(phrase="nodes")} in a
{CONNECTED_GRAPH.key.get_reference(phrase="connected")}, {DIRECTED_GRAPH.key.get_reference(phrase="undirected")}
{WEIGHTED_GRAPH.key.get_reference(phrase="weighted graph")} with the minimum possible total
{EDGE.key.get_reference(phrase="edge")} {WEIGHT.key.get_reference(phrase="weight")}. In other words, it is a
{SUBSET.key.get_reference(phrase="subset")}
of the
{EDGE.key.get_reference(phrase="edges")} of the {GRAPH.key.get_reference(phrase="graph")} that forms a
{TREE.key.get_reference(phrase="tree")} and includes every {NODE.key.get_reference(phrase="node")}, such that the sum of
the {WEIGHT.key.get_reference(phrase="weights")} of the {EDGE.key.get_reference(phrase="edges")} is minimized.

---

Consider a {CONNECTED_GRAPH.key.get_reference(phrase="connected")}, {DIRECTED_GRAPH.key.get_reference(phrase="undirected")}
{WEIGHTED_GRAPH.key.get_reference(phrase="weighted graph")} of three cities "A", "B", and "C", where
the road A-B has {WEIGHT.key.get_reference(phrase="weight")} 1, B-C has {WEIGHT.key.get_reference(phrase="weight")}
2, and A-C has {WEIGHT.key.get_reference(phrase="weight")} 4. The minimum spanning 
{TREE.key.get_reference(phrase="tree")} connects all three cities using roads A-B and B-C (total
{WEIGHT.key.get_reference(phrase="weight")} 3), since 
including A-C instead would give a larger total {EDGE.key.get_reference(phrase="edge")}
{WEIGHT.key.get_reference(phrase="weight")}.

:::question
In the same {WEIGHTED_GRAPH.key.get_reference(phrase="weighted graph")}, suppose road A-C now has {WEIGHT.key.get_reference(phrase="weight")} 1 instead of 4. Which roads form the minimum spanning {TREE.key.get_reference(phrase="tree")}?
- A) A-B and A-C, with total {WEIGHT.key.get_reference(phrase="weight")} 2
- B) B-C and A-C, with total {WEIGHT.key.get_reference(phrase="weight")} 3
- C) A-B and B-C, with total {WEIGHT.key.get_reference(phrase="weight")} 3
- D) All three roads
Correct: A
:::
"""


MINIMUM_SPANNING_TREE = _MinimumSpanningTree(
    key=DefinitionKey(
        name="minimum_spanning_tree",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["MST"],
)
