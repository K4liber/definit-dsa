from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.directed_graph import DIRECTED_GRAPH
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.node import NODE


class _InDegree(Definition):
    forms = ("in-degrees",)

    plain_mentions = ("point", "points")

    def _get_content(self) -> str:
        return f"""
The in-degree of a {NODE.key.get_reference(phrase="node")} in a 
{DIRECTED_GRAPH.key.get_reference(phrase="directed graph")} is the number of
{EDGE.key.get_reference(phrase="edges")} that point into that {NODE.key.get_reference(phrase="node")}.

---

Take a {DIRECTED_GRAPH.key.get_reference(phrase="directed graph")} with the 
{EDGE.key.get_reference(phrase="edges")} "A→C" and "B→C". Two {EDGE.key.get_reference(phrase="edges")} point into 
{NODE.key.get_reference(phrase="node")} "C", so its in-degree is 2. No {EDGE.key.get_reference(phrase="edge")} points
into "A",
so the in-degree of "A" is 0.

:::question
In a {DIRECTED_GRAPH.key.get_reference(phrase="directed graph")} with {EDGE.key.get_reference(phrase="edges")} A→D, B→D, C→D, what is the in-degree of {NODE.key.get_reference(phrase="node")} D?
- A) 0
- B) 1
- C) 2
- D) 3
Correct: D
:::
"""


IN_DEGREE = _InDegree(
    key=DefinitionKey(
        name="in-degree",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("indegree",),
)
