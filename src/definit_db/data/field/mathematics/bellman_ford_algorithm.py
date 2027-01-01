from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.bound import BOUND
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.cycle import CYCLE
from definit_db.data.field.mathematics.dijkstras_algorithm import DIJKSTRAS_ALGORITHM
from definit_db.data.field.mathematics.directed_graph import DIRECTED_GRAPH
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.edge_relaxation import EDGE_RELAXATION
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.graph_distance import GRAPH_DISTANCE
from definit_db.data.field.mathematics.iteration import ITERATION
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.path import PATH
from definit_db.data.field.mathematics.weight import WEIGHT
from definit_db.data.field.mathematics.weighted_graph import WEIGHTED_GRAPH


class _BellmanFordAlgorithm(Definition):
    plain_mentions = (
        "applications",
        "direct",
        "means",
        "process",
        "processed",
        "sets",
    )

    def _get_content(self) -> str:
        return f"""
A {ALGORITHM.key.get_reference()} that {COMPUTATION.key.get_reference("computes")} shortest
{PATH.key.get_reference("paths")} from a single source {NODE.key.get_reference()} to all other
{NODE.key.get_reference(phrase="nodes")} in a {WEIGHTED_GRAPH.key.get_reference(phrase="weighted graph")}. The
{ALGORITHM.key.get_reference(phrase="algorithm")} {ITERATION.key.get_reference("iteratively")} applies
{EDGE_RELAXATION.key.get_reference(phrase="edge relaxation")} {OPERATION.key.get_reference("operations")} on
{EDGE.key.get_reference("edges")} by updating {GRAPH_DISTANCE.key.get_reference("distances")} if a shorter
{PATH.key.get_reference(phrase="path")} is found, repeating this process for each
{NODE.key.get_reference(phrase="node")} in the {GRAPH.key.get_reference(phrase="graph")}. Unlike
{DIJKSTRAS_ALGORITHM.key.get_reference("Dijkstra's algorithm")}, Bellman-Ford can handle negative
{EDGE.key.get_reference(phrase="edge")} {WEIGHT.key.get_reference(phrase="weights")} and can detect
negative-{WEIGHT.key.get_reference(phrase="weight")} {CYCLE.key.get_reference("cycles")},
making it more versatile
for certain applications.

---

We have {NODE.key.get_reference(phrase="nodes")} A, B, C, D, E and {DIRECTED_GRAPH.key.get_reference(phrase="directed")}
{WEIGHT.key.get_reference(phrase="weighted")} {EDGE.key.get_reference("edges")}
({LIST.key.get_reference(phrase="listed")} in the {ORDER.key.get_reference(phrase="order")} they are
{EDGE_RELAXATION.key.get_reference(phrase="relaxed")} each {ITERATION.key.get_reference()}):

(B, C) = -4

(C, D) = -2

(A, B) = 3

(A, D) = 10

(D, E) = 1

Source: A. Initial {GRAPH_DISTANCE.key.get_reference(phrase="distances")}: (A: 0, B: ∞, C: ∞, D: ∞, E: ∞)

Goal: find the shortest {PATH.key.get_reference("paths")} from source A to all {NODE.key.get_reference(phrase="nodes")}.

dist[x] means the current shortest {GRAPH_DISTANCE.key.get_reference(phrase="distance")} from A to x.

V (number of {NODE.key.get_reference(phrase="nodes")}) = 5, so the
{ALGORITHM.key.get_reference(phrase="algorithm")}
performs at most V-1 = 4 {ITERATION.key.get_reference("iterations")}.

{ITERATION.key.get_reference(phrase="Iteration")} 1 applies
{EDGE_RELAXATION.key.get_reference(phrase="relaxations")} in the {LIST.key.get_reference(phrase="listed")}
{EDGE.key.get_reference(phrase="edge")} {ORDER.key.get_reference(phrase="order")}.

{EDGE_RELAXATION.key.get_reference(phrase="Relax")} B->C with {WEIGHT.key.get_reference(phrase="weight")} -4:
dist[C] = min(∞, ∞ + (-4)) = ∞, because dist[B] is
still unknown.

{EDGE_RELAXATION.key.get_reference(phrase="Relax")} C->D with {WEIGHT.key.get_reference(phrase="weight")} -2:
dist[D] = min(∞, ∞ + (-2)) = ∞, because dist[C] is
still unknown.

{EDGE_RELAXATION.key.get_reference(phrase="Relax")} A->B with {WEIGHT.key.get_reference(phrase="weight")} 3:
dist[B] = min(∞, 0 + 3) = 3.

{EDGE_RELAXATION.key.get_reference(phrase="Relax")} A->D with {WEIGHT.key.get_reference(phrase="weight")} 10:
dist[D] = min(∞, 0 + 10) = 10.

{EDGE_RELAXATION.key.get_reference(phrase="Relax")} D->E with {WEIGHT.key.get_reference(phrase="weight")} 1:
dist[E] = min(∞, 10 + 1) = 11.

After {ITERATION.key.get_reference(phrase="iteration")} 1: (A: 0, B: 3, C: ∞, D: 10, E: 11).

{ITERATION.key.get_reference(phrase="Iteration")} 2 repeats the same
{EDGE_RELAXATION.key.get_reference(phrase="relaxation")}
{ORDER.key.get_reference(phrase="order")}.

{EDGE_RELAXATION.key.get_reference(phrase="Relax")} B->C: dist[C] = min(∞, 3 + (-4)) = -1, so
{PATH.key.get_reference(phrase="path")} A->B->C is discovered.

{EDGE_RELAXATION.key.get_reference(phrase="Relax")} C->D: dist[D] = min(10, -1 + (-2)) = -3, so
{PATH.key.get_reference(phrase="path")} A->B->C->D is discovered.

{EDGE_RELAXATION.key.get_reference(phrase="Relax")} A->B: dist[B] = min(3, 0 + 3) = 3 (no change).

{EDGE_RELAXATION.key.get_reference(phrase="Relax")} A->D: dist[D] = min(-3, 0 + 10) = -3 (no change).

{EDGE_RELAXATION.key.get_reference(phrase="Relax")} D->E: dist[E] = min(11, -3 + 1) = -2, so
{PATH.key.get_reference(phrase="path")} A->B->C->D->E is discovered.

After {ITERATION.key.get_reference(phrase="iteration")} 2: (A: 0, B: 3, C: -1, D: -3, E: -2).

{ITERATION.key.get_reference(phrase="Iteration")} 3 again applies all
{EDGE_RELAXATION.key.get_reference(phrase="relaxations")}.

{EDGE_RELAXATION.key.get_reference(phrase="Relax")} B->C: dist[C] stays -1.

{EDGE_RELAXATION.key.get_reference(phrase="Relax")} C->D: dist[D] stays -3.

{EDGE_RELAXATION.key.get_reference(phrase="Relax")} A->B: dist[B] stays 3.

{EDGE_RELAXATION.key.get_reference(phrase="Relax")} A->D: dist[D] stays -3.

{EDGE_RELAXATION.key.get_reference(phrase="Relax")} D->E: dist[E] stays -2.

No {GRAPH_DISTANCE.key.get_reference(phrase="distance")} changes in {ITERATION.key.get_reference(phrase="iteration")} 3,
so the {ALGORITHM.key.get_reference(phrase="algorithm")} converges early (after 3 of at most 4
{ITERATION.key.get_reference(phrase="iterations")}).

Final shortest {PATH.key.get_reference(phrase="paths")} from A:

A to A: 0.

A to B: 3 via A->B.

A to C: -1 via A->B->C.

A to D: -3 via A->B->C->D (better than direct A->D = 10).

A to E: -2 via A->B->C->D->E.

This {EDGE.key.get_reference(phrase="edge")} {ORDER.key.get_reference(phrase="order")} explains why multiple
{ITERATION.key.get_reference(phrase="iterations")} are needed: B->C and C->D are processed before A->B, so dist[B] is
still ∞ when B->C is first {EDGE_RELAXATION.key.get_reference(phrase="relaxed")} in
{ITERATION.key.get_reference(phrase="iteration")} 1. Only after A->B sets
dist[B] = 3 can improvements propagate in {ITERATION.key.get_reference(phrase="iteration")} 2. In general, a chain of k
hops may need up to k {ITERATION.key.get_reference(phrase="iterations")} to fully propagate, which is why the V-1
{BOUND.key.get_reference(phrase="bound")}
appears.

:::question
How does the Bellman-Ford {ALGORITHM.key.get_reference(phrase="algorithm")} {COMPUTATION.key.get_reference(phrase="compute")} shortest {PATH.key.get_reference(phrase="paths")} in a {WEIGHTED_GRAPH.key.get_reference(phrase="weighted graph")}?
- A) By using a {CYCLE.key.get_reference(phrase="cycle")}
- B) By {ITERATION.key.get_reference(phrase="iteratively")} applying {EDGE_RELAXATION.key.get_reference(phrase="edge relaxation")}, updating {GRAPH_DISTANCE.key.get_reference(phrase="distances")} when a shorter {PATH.key.get_reference(phrase="path")} is found
- C) By marking every {EDGE.key.get_reference(phrase="edge")} once
- D) By removing every {CYCLE.key.get_reference(phrase="cycle")}
Correct: B
:::
"""


BELLMAN_FORD_ALGORITHM = _BellmanFordAlgorithm(
    key=DefinitionKey(
        name="bellman_ford_algorithm",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("Bellman-Ford",),
)
