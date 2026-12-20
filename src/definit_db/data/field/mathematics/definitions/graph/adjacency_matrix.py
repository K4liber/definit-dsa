from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.matrix import MATRIX
from definit_db.data.field.mathematics.definitions.graph.edge import EDGE
from definit_db.data.field.mathematics.definitions.graph.graph import GRAPH
from definit_db.data.field.mathematics.definitions.graph.node import NODE
from definit_db.data.field.mathematics.definitions.notations.label import LABEL


class _AdjacencyMatrix(Definition):
    def _get_content(self) -> str:
        return f"""
A way of representing a {GRAPH.key.get_reference(phrase="graph")} as a 
{MATRIX.key.get_reference(phrase="matrix")}.

If the rows and columns correspond to the {NODE.key.get_reference(phrase="nodes")} of the
{GRAPH.key.get_reference(phrase="graph")}, then the entry in row i, column j indicates whether there is an
{EDGE.key.get_reference(phrase="edge")} from {NODE.key.get_reference(phrase="node")} i to
{NODE.key.get_reference(phrase="node")} j.

---

Consider three {NODE.key.get_reference(phrase="nodes")} {LABEL.key.get_reference(phrase="labeled")} 1, 2, and 3. If there is an
{EDGE.key.get_reference(phrase="edge")} between {NODE.key.get_reference(phrase="node")} 1 and
{NODE.key.get_reference(phrase="node")} 2, and between {NODE.key.get_reference(phrase="node")} 2 and
{NODE.key.get_reference(phrase="node")} 3, the adjacency {MATRIX.key.get_reference(phrase="matrix")} would contain a 1
at positions (1,2) and (2,3), and 0 everywhere else.
"""


ADJACENCY_MATRIX = _AdjacencyMatrix(
    key=DefinitionKey(
        name="adjacency matrix",
        field=FieldName.MATHEMATICS,
    )
)
