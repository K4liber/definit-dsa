from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.directed_acyclic_graph import DIRECTED_ACYCLIC_GRAPH
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.in_degree import IN_DEGREE
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.sorting import SORTING
from definit_db.data.field.mathematics.topological_sort import TOPOLOGICAL_SORT


class _KahnsAlgorithm(Definition):
    def _get_content(self) -> str:
        return f"""
Kahn's Algorithm is an {ALGORITHM.key.get_reference(phrase="algorithm")} for
{TOPOLOGICAL_SORT.key.get_reference(phrase="topological sorting")} a
{DIRECTED_ACYCLIC_GRAPH.key.get_reference(phrase="directed acyclic graph")}. It repeatedly chooses a
{NODE.key.get_reference(phrase="node")} with {IN_DEGREE.key.get_reference(phrase="in-degree")} zero, appends it to the
{ORDER.key.get_reference(phrase="ordering")}, and removes its outgoing {EDGE.key.get_reference(phrase="edges")}. If
every
{NODE.key.get_reference(phrase="node")} is removed, the {RESULT.key.get_reference(phrase="result")} is a
{TOPOLOGICAL_SORT.key.get_reference(phrase="topological ordering")}.

---

Given the {DIRECTED_ACYCLIC_GRAPH.key.get_reference(phrase="DAG")} A→B→D, A→C→D:

{IN_DEGREE.key.get_reference(phrase="In-degrees")}: A=0, B=1, C=1, D=2

Step 1: Pick A ({IN_DEGREE.key.get_reference(phrase="in-degree")} 0) → remove {EDGE.key.get_reference(phrase="edges")} A→B, A→C → {IN_DEGREE.key.get_reference(phrase="in-degrees")}: B=0, C=0, D=2

Step 2: Pick B ({IN_DEGREE.key.get_reference(phrase="in-degree")} 0) → remove {EDGE.key.get_reference(phrase="edge")} B→D → {IN_DEGREE.key.get_reference(phrase="in-degrees")}: C=0, D=1

Step 3: Pick C ({IN_DEGREE.key.get_reference(phrase="in-degree")} 0) → remove {EDGE.key.get_reference(phrase="edge")} C→D → {IN_DEGREE.key.get_reference(phrase="in-degrees")}: D=0

Step 4: Pick D ({IN_DEGREE.key.get_reference(phrase="in-degree")} 0) → done

{RESULT.key.get_reference(phrase="Result")}: [A, B, C, D] ✓

:::question
How does Kahn's {ALGORITHM.key.get_reference(phrase="algorithm")} perform {TOPOLOGICAL_SORT.key.get_reference(phrase="topological sorting")} of a {DIRECTED_ACYCLIC_GRAPH.key.get_reference(phrase="directed acyclic graph")}?
- A) It repeatedly chooses the {NODE.key.get_reference(phrase="node")} with the highest {IN_DEGREE.key.get_reference(phrase="in-degree")}
- B) It {SORTING.key.get_reference(phrase="sorts")} {NODE.key.get_reference(phrase="nodes")} alphabetically
- C) It repeatedly chooses a {NODE.key.get_reference(phrase="node")} with {IN_DEGREE.key.get_reference(phrase="in-degree")} zero, appends it to the {ORDER.key.get_reference(phrase="ordering")}, and removes its outgoing {EDGE.key.get_reference(phrase="edges")}
- D) It removes all {EDGE.key.get_reference(phrase="edges")} first
Correct: C
:::
"""


KAHNS_ALGORITHM = _KahnsAlgorithm(
    key=DefinitionKey(
        name="Kahn's Algorithm",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["Kahn's topological sort"],
)
