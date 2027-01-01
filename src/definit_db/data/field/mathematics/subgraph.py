from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.subset import SUBSET


class _Subgraph(Definition):
    def _get_content(self) -> str:
        return f"""
A {GRAPH.key.get_reference()} formed from a {SUBSET.key.get_reference()} of the {NODE.key.get_reference("nodes")} and
{EDGE.key.get_reference("edges")} of another {GRAPH.key.get_reference(phrase="graph")}.

---

Start with a {GRAPH.key.get_reference()} of cities "A", "B", "C", and "D" with the {EDGE.key.get_reference("edges")}
"A-B", "B-C", and "C-D". Keeping only the {NODE.key.get_reference("nodes")} "A", "B", "C" together with the
{EDGE.key.get_reference(phrase="edges")} "A-B" and "B-C" gives a subgraph of the original
{GRAPH.key.get_reference(phrase="graph")}.

:::question
In this example, what does keeping only A, B, C and the {EDGE.key.get_reference(phrase="edges")} A-B and B-C give?
- A) A subgraph: a {GRAPH.key.get_reference(phrase="graph")} formed from a {SUBSET.key.get_reference(phrase="subset")} of the {NODE.key.get_reference(phrase="nodes")} and {EDGE.key.get_reference(phrase="edges")} of another {GRAPH.key.get_reference(phrase="graph")}
- B) The same {GRAPH.key.get_reference(phrase="graph")}
- C) A {GRAPH.key.get_reference(phrase="graph")} with additional {NODE.key.get_reference(phrase="nodes")}
- D) A single {NODE.key.get_reference(phrase="node")} without {EDGE.key.get_reference(phrase="edges")}
Correct: A
:::
"""


SUBGRAPH = _Subgraph(
    key=DefinitionKey(
        name="subgraph",
        field=FieldName.MATHEMATICS,
    )
)
