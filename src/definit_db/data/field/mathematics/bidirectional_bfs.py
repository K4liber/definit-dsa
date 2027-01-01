from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.bidirectional_search import BIDIRECTIONAL_SEARCH
from definit_db.data.field.mathematics.breadth_first_search import BREADTH_FIRST_SEARCH
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.path import PATH
from definit_db.data.field.mathematics.randomness import RANDOMNESS
from definit_db.data.field.mathematics.search_frontier import SEARCH_FRONTIER


class _BidirectionalBFS(Definition):
    def _get_content(self) -> str:
        return f"""
Bidirectional BFS is a {BIDIRECTIONAL_SEARCH.key.get_reference(phrase="bidirectional search")} technique that runs
{BREADTH_FIRST_SEARCH.key.get_reference(phrase="breadth-first search")} from both a start
{NODE.key.get_reference(phrase="node")} and a target {NODE.key.get_reference(phrase="node")} in a
{GRAPH.key.get_reference(phrase="graph")}. The search stops when the two
{SEARCH_FRONTIER.key.get_reference(phrase="frontiers")} meet, allowing the
{ALGORITHM.key.get_reference()} to reconstruct a {PATH.key.get_reference(phrase="path")} between the start and target
while often exploring fewer {NODE.key.get_reference(phrase="nodes")} than a single
{BREADTH_FIRST_SEARCH.key.get_reference(phrase="breadth-first search")}.

---

Finding the {PATH.key.get_reference(phrase="path")} from S to T:
{NODE.key.get_reference("Nodes")}: S, A, B, C, T — {EDGE.key.get_reference(phrase="edges")}: S–A, A–B, B–C, C–T


Forward  {BREADTH_FIRST_SEARCH.key.get_reference(phrase="BFS")} from S: step 1 → {{A}},  step 2 → {{B}}

Backward {BREADTH_FIRST_SEARCH.key.get_reference(phrase="BFS")} from T: step 1 → {{C}},  step 2 → {{B}}


Both {SEARCH_FRONTIER.key.get_reference(phrase="frontiers")} reach B → {PATH.key.get_reference(phrase="path")}: S
→ A → B → C → T

:::question
Bidirectional BFS is a {BIDIRECTIONAL_SEARCH.key.get_reference(phrase="bidirectional search")} technique that stops when the two {SEARCH_FRONTIER.key.get_reference(phrase="frontiers")} meet. Which search does it run from both the start and the target {NODE.key.get_reference(phrase="node")}?
- A) A walk from only the start {NODE.key.get_reference(phrase="node")}
- B) A walk from only the target {NODE.key.get_reference(phrase="node")}
- C) {BREADTH_FIRST_SEARCH.key.get_reference(phrase="Breadth-first search")}
- D) A {RANDOMNESS.key.get_reference(phrase="random")} walk
Correct: C
:::
"""


BIDIRECTIONAL_BFS = _BidirectionalBFS(
    key=DefinitionKey(
        name="bidirectional BFS",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("bidirectional breadth-first search",),
)
