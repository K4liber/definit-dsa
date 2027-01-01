from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.acyclic import ACYCLIC
from definit_db.data.field.mathematics.cycle import CYCLE
from definit_db.data.field.mathematics.directed_graph import DIRECTED_GRAPH
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.node import NODE


class _DirectedAcyclicGraph(Definition):
    plain_mentions = ("mean",)

    def _get_content(self) -> str:
        return f"""
A {DIRECTED_GRAPH.key.get_reference(phrase="directed graph")} is {ACYCLIC.key.get_reference(phrase="acyclic")}
if it contains no {CYCLE.key.get_reference(phrase="cycles")} when following the arrows.

---

Picture three tasks "A", "B", and "C" as {NODE.key.get_reference(phrase="nodes")}, where the 
{EDGE.key.get_reference(phrase="edges")} "A→B" and "B→C" mean "must finish before". Following the arrows 
you can never return to a task you already completed, so this 
{DIRECTED_GRAPH.key.get_reference(phrase="directed graph")} has no {CYCLE.key.get_reference(phrase="cycle")} 
and is a directed acyclic graph.

:::question
A {DIRECTED_GRAPH.key.get_reference(phrase="directed graph")} has {EDGE.key.get_reference(phrase="edges")} A→B, B→C, and C→A. Is it a directed acyclic graph?
- A) Yes, it contains no {CYCLE.key.get_reference(phrase="cycle")}
- B) No, it contains the {CYCLE.key.get_reference(phrase="cycle")} A→B→C→A
- C) Yes, because every {NODE.key.get_reference(phrase="node")} has an {EDGE.key.get_reference(phrase="edge")}
- D) No, because it has no {EDGE.key.get_reference(phrase="edges")}
Correct: B
:::
"""


DIRECTED_ACYCLIC_GRAPH = _DirectedAcyclicGraph(
    key=DefinitionKey(
        name="directed_acyclic_graph",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("DAG",),
)
