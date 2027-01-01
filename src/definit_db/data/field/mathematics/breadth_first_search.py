from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.adjacent import ADJACENT
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.node_depth import NODE_DEPTH
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.path import PATH
from definit_db.data.field.mathematics.term import TERM
from definit_db.data.field.mathematics.weighted_graph import WEIGHTED_GRAPH


class _BreadthFirstSearch(Definition):
    def _get_content(self) -> str:
        return f"""
An {ALGORITHM.key.get_reference()} for traversing or searching a {GRAPH.key.get_reference()} structure. It explores all
{NODE.key.get_reference("nodes")} at the current {NODE_DEPTH.key.get_reference(phrase="depth")} level before
moving to {NODE.key.get_reference(phrase="nodes")}
at the next {NODE_DEPTH.key.get_reference(phrase="depth")} level. The
{ALGORITHM.key.get_reference(phrase="algorithm")} starts at a given
{NODE.key.get_reference(phrase="node")} and systematically visits all
{ADJACENT.key.get_reference(phrase="neighboring")}
{NODE.key.get_reference(phrase="nodes")} first, then visits all unvisited {ADJACENT.key.get_reference(phrase="neighbors")} of those {ADJACENT.key.get_reference(phrase="neighbors")}, and so on. This
level-by-level exploration ensures that the shortest {PATH.key.get_reference()} (in
{TERM.key.get_reference(phrase="terms")} of
number of
{EDGE.key.get_reference("edges")}) is found first in non-{WEIGHTED_GRAPH.key.get_reference("weighted graphs")}.

---

{GRAPH.key.get_reference("Graph")} {EDGE.key.get_reference("edges")}: A–B, A–C, B–D, B–E

BFS (Breadth-First Search) from {NODE.key.get_reference("node")} A:


Level 0: [A]

Level 1: [B, C] ({ADJACENT.key.get_reference(phrase="neighbors")} of A)

Level 2: [D, E] (unvisited {ADJACENT.key.get_reference(phrase="neighbors")} of B)


Visit {ORDER.key.get_reference(phrase="order")}: A, B, C, D, E

:::question
A {GRAPH.key.get_reference(phrase="graph")} has {EDGE.key.get_reference(phrase="edges")} A-C, A-B, B-D, and B-E, and {ADJACENT.key.get_reference(phrase="neighbors")} are visited in that {ORDER.key.get_reference(phrase="order")}. Which visit {ORDER.key.get_reference(phrase="order")} is valid for breadth-first search from A?
- A) A, B, C, D, E
- B) A, C, B, D, E
- C) A, C, D, B, E
- D) A, B, D, C, E
Correct: B
:::
"""


BREADTH_FIRST_SEARCH = _BreadthFirstSearch(
    DefinitionKey(name="breadth-first search", field=FieldName.MATHEMATICS),
    aliases=("BFS", "breadth first search"),
)
