from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.acyclic import ACYCLIC
from definit_db.data.field.mathematics.cycle import CYCLE
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.node import NODE


class _AcyclicGraph(Definition):
    def _get_content(self) -> str:
        return f"""
A {GRAPH.key.get_reference(phrase="graph")} is {ACYCLIC.key.get_reference(phrase="acyclic")}
if it contains no {CYCLE.key.get_reference(phrase="cycles")}.

---

Consider cities "A", "B", and "C" connected as A-B and B-C, with no {EDGE.key.get_reference(phrase="link")} back
from "C" to "A". To return to the starting {NODE.key.get_reference(phrase="node")}, you must
use at least one {EDGE.key.get_reference(phrase="edge")} twice. This
{GRAPH.key.get_reference(phrase="graph")} is therefore {ACYCLIC.key.get_reference(phrase="acyclic")}.

:::question
In this example, why is this {GRAPH.key.get_reference(phrase="graph")} {ACYCLIC.key.get_reference(phrase="acyclic")}?
- A) Because it has exactly three {NODE.key.get_reference(phrase="nodes")}
- B) Because every pair of {NODE.key.get_reference(phrase="nodes")} is connected
- C) Because it contains no {CYCLE.key.get_reference(phrase="cycles")}: to return to the starting {NODE.key.get_reference(phrase="node")} you would have to use at least one {EDGE.key.get_reference(phrase="edge")} twice
- D) Because it has a {EDGE.key.get_reference(phrase="link")} from "C" back to "A"
Correct: C
:::
"""


ACYCLIC_GRAPH = _AcyclicGraph(
    key=DefinitionKey(
        name="acyclic graph",
        field=FieldName.MATHEMATICS,
    )
)
