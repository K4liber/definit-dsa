from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.distinctness import DISTINCTNESS
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.path import PATH


class _Cycle(Definition):
    forms = ("cycles",)

    def _get_content(self) -> str:
        return f"""
A cycle in a {GRAPH.key.get_reference(phrase="graph")} is a non-empty {PATH.key.get_reference(phrase="path")} 
in which only the first and last {NODE.key.get_reference(phrase="nodes")} are equal.

---

In a {GRAPH.key.get_reference(phrase="graph")} of cities "A", "B", and "C" connected as A-B, B-C, and C-A, 
the {PATH.key.get_reference(phrase="path")} A-B-C-A starts and ends at the same 
{NODE.key.get_reference(phrase="node")} "A" while visiting the others once. That closed walk is a cycle.

:::question
Is the {PATH.key.get_reference(phrase="path")} A-B-C-D-A a cycle?
- A) Yes, it is a closed walk
- B) No, because no {NODE.key.get_reference(phrase="nodes")} repeat
- C) No, because it is empty
- D) No, because A appears twice in the middle
Correct: A
:::
"""


CYCLE = _Cycle(
    key=DefinitionKey(
        name="cycle",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("circuit", "closed path"),
)
