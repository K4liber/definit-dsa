from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.algorithm import ALGORITHM
from definit_db.data.field.mathematics.definitions.fundamental.adjacent import ADJACENT
from definit_db.data.field.mathematics.definitions.fundamental.order import ORDER
from definit_db.data.field.mathematics.definitions.graph.edge import EDGE
from definit_db.data.field.mathematics.definitions.graph.graph import GRAPH
from definit_db.data.field.mathematics.definitions.graph.node import NODE
from definit_db.data.field.mathematics.definitions.graph.path import PATH
from definit_db.data.field.mathematics.definitions.graph.weighted_graph import WEIGHTED_GRAPH
from definit_db.data.field.mathematics.definitions.notations.term import TERM
from definit_db.data.field.mathematics.definitions.tree.node_depth import NODE_DEPTH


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
"""


BREADTH_FIRST_SEARCH = _BreadthFirstSearch(
    DefinitionKey(name="breadth-first search", field=FieldName.MATHEMATICS),
    aliases=("BFS", "breadth first search"),
)
