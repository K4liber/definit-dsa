from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.knowledge import KNOWLEDGE
from definit_db.data.field.mathematics.admissible_heuristic import ADMISSIBLE_HEURISTIC
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.dijkstras_algorithm import DIJKSTRAS_ALGORITHM
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.graph_distance import GRAPH_DISTANCE
from definit_db.data.field.mathematics.heuristic import HEURISTIC
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.optimal_solution import OPTIMAL_SOLUTION
from definit_db.data.field.mathematics.path import PATH
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.weight import WEIGHT
from definit_db.data.field.mathematics.weighted_graph import WEIGHTED_GRAPH


class _AStarAlgorithm(Definition):
    plain_mentions = ("domain",)

    def _get_content(self) -> str:
        return f"""
An informed best-first {ALGORITHM.key.get_reference()} that finds the shortest
{PATH.key.get_reference()} between two {NODE.key.get_reference("nodes")} in a
{WEIGHTED_GRAPH.key.get_reference(phrase="weighted graph")}. It
extends {DIJKSTRAS_ALGORITHM.key.get_reference("Dijkstra's algorithm")} by using a
{HEURISTIC.key.get_reference("heuristic function")} to estimate the {GRAPH_DISTANCE.key.get_reference("distance")} from
the current {NODE.key.get_reference(phrase="node")} to the goal {NODE.key.get_reference(phrase="node")}, allowing it to
prioritize more promising {PATH.key.get_reference(phrase="paths")} and find the shortest
{PATH.key.get_reference(phrase="path")} more {EFFICIENCY.key.get_reference(phrase="efficiently")}. The
{ALGORITHM.key.get_reference(phrase="algorithm")} maintains two costs: the actual cost from the start
{NODE.key.get_reference(phrase="node")} (g-score) and the estimated total cost through the current
{NODE.key.get_reference(phrase="node")} to the goal (f-score = g-score +
{HEURISTIC.key.get_reference(phrase="heuristic")}). An {ADMISSIBLE_HEURISTIC.key.get_reference(phrase="admissible")} {HEURISTIC.key.get_reference(phrase="heuristic")}
(never overestimating the actual cost) guarantees the
{OPTIMAL_SOLUTION.key.get_reference("optimal")} {PATH.key.get_reference(phrase="path")} when the search keeps other
{PATH.key.get_reference(phrase="paths")} open. If the search removes {NODE.key.get_reference(phrase="nodes")} and never
uses them again, it also needs another rule: each {HEURISTIC.key.get_reference(phrase="heuristic")} estimate must never
exceed the cost of an {EDGE.key.get_reference(phrase="edge")} plus the estimate at the next
{NODE.key.get_reference(phrase="node")}.

---

Consider {NODE.key.get_reference(phrase="nodes")} A, B, C, D, E with {WEIGHT.key.get_reference(phrase="weighted")}
{EDGE.key.get_reference("edges")}: 
(A, B)=1, (A, C)=2, (B, C)=2, (B, D)=5, (C, D)=1, (D, E)=3.


Goal: find the shortest {PATH.key.get_reference()} from A (start) to E (goal).


Candidate {PATH.key.get_reference(phrase="path")} 1: A -> B -> C -> D -> E has cost 1 + 2 + 1 + 3 = 7.

Candidate {PATH.key.get_reference(phrase="path")} 2: A -> C -> D -> E has cost 2 + 1 + 3 = 6, which is 
{OPTIMAL_SOLUTION.key.get_reference("optimal")}.

Because this is a tiny example, we can {COMPUTATION.key.get_reference(phrase="compute")} those two {PATH.key.get_reference(phrase="path")} costs by hand at the
start. That is only a quick sanity check. In general, the {ALGORITHM.key.get_reference()} does not know the best
{PATH.key.get_reference(phrase="path")} cost in advance, so it must still explore step by step.


Assume {HEURISTIC.key.get_reference(phrase="heuristic")} estimates to E are: h(A)=6, h(B)=6, h(C)=4, h(D)=3, h(E)=0.

These {HEURISTIC.key.get_reference(phrase="heuristic")} values are chosen only for this small worked example to
illustrate how A* ranks {NODE.key.get_reference(phrase="nodes")}. They are not a fixed built-in
{HEURISTIC.key.get_reference(phrase="heuristic")}; for a real {PROBLEM.key.get_reference(phrase="problem")}, the
{HEURISTIC.key.get_reference(phrase="heuristic function")} is defined from domain {KNOWLEDGE.key.get_reference()} (for example, geometry or
other {PROBLEM.key.get_reference(phrase="problem")}-specific structure).


At each step, expand the {NODE.key.get_reference(phrase="node")} with lowest f-score, where f = g + h and g is known
cost from A.


Step 1: start at A with g(A)=0, h(A)=6, f(A)=6. Open={{A:6}}, Closed={{}}.

Step 2: visit A. Discover B with g=1, h=6, f=7 and C with g=2, h=4, f=6. Open={{C:6, B:7}}, Closed={{A}}.

Step 3: visit C. Discover D with g=3, h=3, f=6. Open={{D:6, B:7}}, Closed={{A, C}}.

Step 4: visit D. Discover E with g=6, h=0, f=6. Open={{E:6, B:7}}, Closed={{A, C, D}}.

Step 5: visit E. Goal reached.


{RESULT.key.get_reference(phrase="Result")}: the shortest {PATH.key.get_reference(phrase="path")} is A -> C -> D ->
E with total cost 6.
{NODE.key.get_reference(phrase="Node")} B is never expanded because its f-score (7) stays worse than the
{OPTIMAL_SOLUTION.key.get_reference("optimal")} {PATH.key.get_reference(phrase="path")} score (6), so the
{HEURISTIC.key.get_reference(phrase="heuristic")} steers the search and improves
{EFFICIENCY.key.get_reference("efficiency")}.

:::question
A* ranks a {NODE.key.get_reference(phrase="node")} by `f = g + h`, where `h` estimates the remaining distance to the goal. Which option describes how it extends {DIJKSTRAS_ALGORITHM.key.get_reference(phrase="Dijkstra's algorithm")}?
- A) By ignoring {EDGE.key.get_reference(phrase="edge")} {WEIGHT.key.get_reference(phrase="weights")}
- B) By searching only from the goal
- C) By using a {HEURISTIC.key.get_reference(phrase="heuristic")} function to estimate the {GRAPH_DISTANCE.key.get_reference(phrase="distance")} from the current {NODE.key.get_reference(phrase="node")} to the goal, prioritizing more promising {PATH.key.get_reference(phrase="paths")}
- D) By removing the {GRAPH.key.get_reference(phrase="graph")}
Correct: C
:::
"""


A_STAR_ALGORITHM = _AStarAlgorithm(
    DefinitionKey(name="A-star algorithm", field=FieldName.MATHEMATICS),
    aliases=("A*", "A-star"),
)
