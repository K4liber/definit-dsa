from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.graph.directed_graph import DIRECTED_GRAPH
from definit_db.data.field.mathematics.definitions.graph.edge import EDGE
from definit_db.data.field.mathematics.definitions.graph.node import NODE


class _InDegree(Definition):
    forms = ("in-degrees",)

    def _get_content(self) -> str:
        return f"""
The in-degree of a {NODE.key.get_reference(phrase="node")} in a 
{DIRECTED_GRAPH.key.get_reference(phrase="directed graph")} is the {NUMBER.key.get_reference(phrase="number")} of 
{EDGE.key.get_reference(phrase="edges")} that point into that {NODE.key.get_reference(phrase="node")}.

---

Take a {DIRECTED_GRAPH.key.get_reference(phrase="directed graph")} with the 
{EDGE.key.get_reference(phrase="edges")} "A→C" and "B→C". Two {EDGE.key.get_reference(phrase="edges")} point into 
{NODE.key.get_reference(phrase="node")} "C", so its in-degree is 2. No {EDGE.key.get_reference(phrase="edge")} points
into "A",
so the in-degree of "A" is 0.
"""


IN_DEGREE = _InDegree(
    key=DefinitionKey(
        name="in-degree",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("indegree",),
)
