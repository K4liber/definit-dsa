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
In this example, why is the {PATH.key.get_reference(phrase="path")} A-B-C-A a cycle?
- A) Because all its {NODE.key.get_reference(phrase="nodes")} are {DISTINCTNESS.key.get_reference(phrase="distinct")}
- B) Because it is a non-empty {PATH.key.get_reference(phrase="path")} in which only the first and last {NODE.key.get_reference(phrase="nodes")} are equal: it starts and ends at "A" while visiting the others once
- C) Because it has no {EDGE.key.get_reference(phrase="edges")}
- D) Because it visits "A" twice in the middle
Correct: B
:::
"""


CYCLE = _Cycle(
    key=DefinitionKey(
        name="cycle",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("circuit", "closed path"),
)
