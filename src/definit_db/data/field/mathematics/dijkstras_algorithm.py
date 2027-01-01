from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.graph_distance import GRAPH_DISTANCE
from definit_db.data.field.mathematics.greedy_algorithm import GREEDY_ALGORITHM
from definit_db.data.field.mathematics.iteration import ITERATION
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.path import PATH
from definit_db.data.field.mathematics.set import SET
from definit_db.data.field.mathematics.weight import WEIGHT
from definit_db.data.field.mathematics.weighted_graph import WEIGHTED_GRAPH


class _DijkstrasAlgorithm(Definition):
    plain_mentions = ("point", "processed")

    def _get_content(self) -> str:
        return f"""
A {GREEDY_ALGORITHM.key.get_reference(phrase="greedy")} {ALGORITHM.key.get_reference()} that finds the shortest
{PATH.key.get_reference("paths")} from a single source {NODE.key.get_reference()} to all other
{NODE.key.get_reference(phrase="nodes")} in a {WEIGHTED_GRAPH.key.get_reference(phrase="weighted graph")} with non-negative
{EDGE.key.get_reference("edge")} {WEIGHT.key.get_reference(phrase="weights")}. The
{ALGORITHM.key.get_reference(phrase="algorithm")} maintains a
{SET.key.get_reference(phrase="set")} of
{NODE.key.get_reference(phrase="nodes")} for which the shortest {GRAPH_DISTANCE.key.get_reference("distance")} from the
source is known, and {ITERATION.key.get_reference("iteratively")} selects the {NODE.key.get_reference(phrase="node")}
with the minimum {GRAPH_DISTANCE.key.get_reference(phrase="distance")} to expand the
{SET.key.get_reference(phrase="set")} until all
{NODE.key.get_reference(phrase="nodes")} are processed.

---

We have {NODE.key.get_reference(phrase="nodes")} A, B, C, D, E and {WEIGHT.key.get_reference(phrase="weighted")}
{EDGE.key.get_reference(phrase="edges")}:


(A, B) = 1

(A, C) = 4

(B, C) = 2

(B, D) = 5

(C, D) = 1

(D, E) = 3

From a single source A, at the beginning, we have a following {GRAPH_DISTANCE.key.get_reference(phrase="distances")}
only considering {NODE.key.get_reference(phrase="nodes")} from the source (A):


A: (A: 0, B: 1, C: 4, D: ∞, E: ∞)


So the the next {NODE.key.get_reference(phrase="node")} to visit is B (we did not visit it yet and it has the smallest
{GRAPH_DISTANCE.key.get_reference(phrase="distance")} from the source).

Visit B: (A: 0, B: 1, C: 3, D: 6, E: ∞)

Visit C: (A: 0, B: 1, C: 3, D: 4, E: ∞)

Visit D: (A: 0, B: 1, C: 3, D: 4, E: 7)

Visit E: (A: 0, B: 1, C: 3, D: 4, E: 7)


At this point all {NODE.key.get_reference(phrase="nodes")} have been visited and the shortest
{PATH.key.get_reference(phrase="paths")} from A to all other {NODE.key.get_reference(phrase="nodes")} have been found:


- A to A: 0

- A to B: 1

- A to C: 3

- A to D: 4

- A to E: 7

:::question
What does Dijkstra's {GREEDY_ALGORITHM.key.get_reference(phrase="greedy algorithm")} find in a {WEIGHTED_GRAPH.key.get_reference(phrase="weighted graph")} with non-negative {EDGE.key.get_reference(phrase="edge")} {WEIGHT.key.get_reference(phrase="weights")}?
- A) The longest {PATH.key.get_reference(phrase="path")} between two {NODE.key.get_reference(phrase="nodes")}
- B) A {PATH.key.get_reference(phrase="path")} through every {NODE.key.get_reference(phrase="node")}
- C) The shortest {PATH.key.get_reference(phrase="paths")} from a single source {NODE.key.get_reference(phrase="node")} to all other {NODE.key.get_reference(phrase="node")}s
- D) All {PATH.key.get_reference(phrase="paths")} in the {GRAPH.key.get_reference(phrase="graph")}
Correct: C
:::
"""


DIJKSTRAS_ALGORITHM = _DijkstrasAlgorithm(
    key=DefinitionKey(
        name="dijkstras_algorithm",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("Dijkstra's algorithm",),
)
