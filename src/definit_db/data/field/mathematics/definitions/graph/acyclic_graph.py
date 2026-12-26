from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.graph.acyclic import ACYCLIC
from definit_db.data.field.mathematics.definitions.graph.cycle import CYCLE
from definit_db.data.field.mathematics.definitions.graph.edge import EDGE
from definit_db.data.field.mathematics.definitions.graph.graph import GRAPH
from definit_db.data.field.mathematics.definitions.graph.node import NODE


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
"""


ACYCLIC_GRAPH = _AcyclicGraph(
    key=DefinitionKey(
        name="acyclic graph",
        field=FieldName.MATHEMATICS,
    )
)
