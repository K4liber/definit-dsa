from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.cycle import CYCLE
from definit_db.data.field.mathematics.dense_graph import DENSE_GRAPH
from definit_db.data.field.mathematics.directed_graph import DIRECTED_GRAPH
from definit_db.data.field.mathematics.dynamic_programming import DYNAMIC_PROGRAMMING
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.graph_distance import GRAPH_DISTANCE
from definit_db.data.field.mathematics.iteration import ITERATION
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.path import PATH
from definit_db.data.field.mathematics.time_complexity import TIME_COMPLEXITY
from definit_db.data.field.mathematics.weight import WEIGHT
from definit_db.data.field.mathematics.weighted_graph import WEIGHTED_GRAPH


class _FloydWarshallAlgorithm(Definition):
    def _get_content(self) -> str:
        return f"""
An {ALGORITHM.key.get_reference()} that finds the shortest {PATH.key.get_reference("paths")} between all pairs of
{NODE.key.get_reference("nodes")} in a {WEIGHTED_GRAPH.key.get_reference(phrase="weighted graph")}. The
{ALGORITHM.key.get_reference(phrase="algorithm")} uses {DYNAMIC_PROGRAMMING.key.get_reference("dynamic programming")} by
{ITERATION.key.get_reference("iteratively")} considering each {NODE.key.get_reference(phrase="node")} as an intermediate
{NODE.key.get_reference(phrase="node")} and updating the {GRAPH_DISTANCE.key.get_reference("distances")} between all
pairs of {NODE.key.get_reference(phrase="nodes")} if a shorter {PATH.key.get_reference(phrase="path")} through the
intermediate {NODE.key.get_reference(phrase="node")} is found. It can handle negative {EDGE.key.get_reference("edge")}
{WEIGHT.key.get_reference(phrase="weights")} but cannot handle negative-{WEIGHT.key.get_reference(phrase="weight")}
{CYCLE.key.get_reference("cycles")}. The
{ALGORITHM.key.get_reference(phrase="algorithm")} has a {TIME_COMPLEXITY.key.get_reference("time complexity")} of O(V³)
where V is the number of {NODE.key.get_reference(phrase="nodes")}, making it
{EFFICIENCY.key.get_reference(phrase="efficient")} for {DENSE_GRAPH.key.get_reference(phrase="dense graphs")} or when
all-pairs shortest {PATH.key.get_reference(phrase="paths")} are needed.

---

Consider a {DIRECTED_GRAPH.key.get_reference(phrase="directed")} {WEIGHTED_GRAPH.key.get_reference(phrase="weighted graph")} with four
{NODE.key.get_reference("nodes")} "A", "B", 
"C", and "D" and the {EDGE.key.get_reference("edges")} "A→B"="3", "A→D"="7", "B→A"="8", "B→C"="2", "C→A"="5", 
"C→D"="1", "D→A"="2". The initial {GRAPH_DISTANCE.key.get_reference("distance")} values are:


A: (A: 0, B: 3, C: ∞, D: 7)

B: (A: 8, B: 0, C: 2, D: ∞)

C: (A: 5, B: ∞, C: 0, D: 1)

D: (A: 2, B: ∞, C: ∞, D: 0)


The {ALGORITHM.key.get_reference(phrase="algorithm")} considers each {NODE.key.get_reference(phrase="node")} in turn as
an intermediate {NODE.key.get_reference(phrase="node")}, shortening any {PATH.key.get_reference()} that becomes cheaper
through it. After allowing "A" as intermediate, the updated {GRAPH_DISTANCE.key.get_reference(phrase="distances")} are:


A: (A: 0, B: 3, C: ∞, D: 7)

B: (A: 8, B: 0, C: 2, D: 15)

C: (A: 5, B: 8, C: 0, D: 1)

D: (A: 2, B: 5, C: ∞, D: 0)


After also allowing "B", the updated {GRAPH_DISTANCE.key.get_reference(phrase="distances")} are:


A: (A: 0, B: 3, C: 5, D: 7)

B: (A: 8, B: 0, C: 2, D: 15)

C: (A: 5, B: 8, C: 0, D: 1)

D: (A: 2, B: 5, C: 7, D: 0)


After also allowing "C", the updated {GRAPH_DISTANCE.key.get_reference(phrase="distances")} are:


A: (A: 0, B: 3, C: 5, D: 6)

B: (A: 7, B: 0, C: 2, D: 3)

C: (A: 5, B: 8, C: 0, D: 1)

D: (A: 2, B: 5, C: 7, D: 0)

After finally allowing "D", the shortest {GRAPH_DISTANCE.key.get_reference("distance")} values between every 
pair of {NODE.key.get_reference(phrase="nodes")} are:


A: (A: 0, B: 3, C: 5, D: 6)

B: (A: 5, B: 0, C: 2, D: 3)

C: (A: 3, B: 6, C: 0, D: 1)

D: (A: 2, B: 5, C: 7, D: 0)

:::question
What does the Floyd-Warshall {ALGORITHM.key.get_reference(phrase="algorithm")} find?
- A) A {PATH.key.get_reference(phrase="path")} through every {NODE.key.get_reference(phrase="node")}
- B) The shortest {PATH.key.get_reference(phrase="paths")} between all pairs of {NODE.key.get_reference(phrase="nodes")} in a {WEIGHTED_GRAPH.key.get_reference(phrase="weighted graph")}
- C) A single shortest {PATH.key.get_reference(phrase="path")}
- D) All {CYCLE.key.get_reference(phrase="cycles")}
Correct: B
:::
"""


FLOYD_WARSHALL_ALGORITHM = _FloydWarshallAlgorithm(
    DefinitionKey(name="Floyd-Warshall algorithm", field=FieldName.MATHEMATICS),
    aliases=("Floyd-Warshall", "Floyd Warshall"),
)
