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
In this example, why is this {DIRECTED_GRAPH.key.get_reference(phrase="directed graph")} {ACYCLIC.key.get_reference(phrase="acyclic")}?
- A) Because it has no {EDGE.key.get_reference(phrase="edges")}
- B) Because following the arrows you can never return to a task you already completed, so it contains no {CYCLE.key.get_reference(phrase="cycle")}
- C) Because every task depends on itself
- D) Because the arrows form a {CYCLE.key.get_reference(phrase="cycle")}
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
