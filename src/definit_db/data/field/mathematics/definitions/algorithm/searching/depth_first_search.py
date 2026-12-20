from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.algorithm import ALGORITHM
from definit_db.data.field.mathematics.definitions.algorithm.searching.backtracking import BACKTRACKING
from definit_db.data.field.mathematics.definitions.fundamental.adjacent import ADJACENT
from definit_db.data.field.mathematics.definitions.fundamental.order import ORDER
from definit_db.data.field.mathematics.definitions.graph.edge import EDGE
from definit_db.data.field.mathematics.definitions.graph.graph import GRAPH
from definit_db.data.field.mathematics.definitions.graph.node import NODE
from definit_db.data.field.mathematics.definitions.graph.path import PATH


class _DepthFirstSearch(Definition):
    def _get_content(self) -> str:
        return f"""
An {ALGORITHM.key.get_reference()} for traversing or searching a {GRAPH.key.get_reference()} structure. It explores as
far as possible along each {PATH.key.get_reference()} before {BACKTRACKING.key.get_reference()}. Starting at a given
{NODE.key.get_reference()}, it follows {EDGE.key.get_reference("edges")} to visit a {ADJACENT.key.get_reference(phrase="neighbor")} and continues exploring
that {ADJACENT.key.get_reference(phrase="neighbor")}'s unvisited {ADJACENT.key.get_reference(phrase="neighbors")}, going deeper into the {GRAPH.key.get_reference(phrase="graph")} until reaching a
dead end, then {BACKTRACKING.key.get_reference(phrase="backtracks")} to explore other {PATH.key.get_reference(phrase="paths")}.

---

{GRAPH.key.get_reference("Graph")} {EDGE.key.get_reference(phrase="edges")}: A–B, A–C, B–D, B–E

DFS (Depth-First Search) from {NODE.key.get_reference("node")} A:


Visit A → go deep to B → go deep to D (dead end) → {BACKTRACKING.key.get_reference(phrase="backtrack")} to B

→ visit E (dead end) → {BACKTRACKING.key.get_reference(phrase="backtrack")} to A → visit C (dead end)


Visit {ORDER.key.get_reference(phrase="order")}: A, B, D, E, C
"""


DEPTH_FIRST_SEARCH = _DepthFirstSearch(
    DefinitionKey(name="depth-first search", field=FieldName.MATHEMATICS),
    aliases=("DFS", "depth first search"),
)
