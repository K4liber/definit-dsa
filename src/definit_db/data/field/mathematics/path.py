from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.distinctness import DISTINCTNESS
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _Path(Definition):
    forms = ("paths",)

    def _get_content(self) -> str:
        return f"""
A path in a {GRAPH.key.get_reference(phrase="graph")} is a {SEQUENCE.key.get_reference(phrase="sequence")} of
{EDGE.key.get_reference(phrase="edges")} which joins a {SEQUENCE.key.get_reference(phrase="sequence")} of
{NODE.key.get_reference(phrase="nodes")} which, by most definitions, are all
{DISTINCTNESS.key.get_reference(phrase="distinct")} (and since the
{NODE.key.get_reference(phrase="nodes")} are {DISTINCTNESS.key.get_reference(phrase="distinct")}, so are the
{EDGE.key.get_reference(phrase="edges")}).

---

In a {GRAPH.key.get_reference(phrase="graph")} of cities "A", "B", "C", and "D" with the 
{EDGE.key.get_reference(phrase="edges")} "A-B", "B-C", and "C-D", the 
{SEQUENCE.key.get_reference(phrase="sequence")} A-B, B-C, C-D is a path: it walks through the
{DISTINCTNESS.key.get_reference(phrase="distinct")} 
{NODE.key.get_reference(phrase="nodes")} A, B, C, D without repeating any of them.

:::question
In this example, why is A-B, B-C, C-D a path?
- A) Because it starts and ends at the same {NODE.key.get_reference(phrase="node")}
- B) Because it uses the {EDGE.key.get_reference(phrase="edge")} "A-B" twice
- C) Because it is a {SEQUENCE.key.get_reference(phrase="sequence")} of {EDGE.key.get_reference(phrase="edges")} which joins a {SEQUENCE.key.get_reference(phrase="sequence")} of {DISTINCTNESS.key.get_reference(phrase="distinct")} {NODE.key.get_reference(phrase="nodes")}: A, B, C, D, without repeating any of them
- D) Because it repeats a {NODE.key.get_reference(phrase="node")}
Correct: C
:::
"""


PATH = _Path(
    key=DefinitionKey(
        name="path",
        field=FieldName.MATHEMATICS,
    )
)
