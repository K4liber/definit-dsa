from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.integer import INTEGER
from definit_db.data.field.mathematics.adjacent import ADJACENT
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.integer import INTEGER as MATHEMATICS_INTEGER
from definit_db.data.field.mathematics.label import LABEL
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.problem import PROBLEM


class _GraphLabeling(Definition):
    def _get_content(self) -> str:
        return f"""
A {PROBLEM.key.get_reference()} of assigning {LABEL.key.get_reference(phrase="labels")}, traditionally 
represented by {INTEGER.key.get_reference(phrase="integers")}, to {EDGE.key.get_reference(phrase="edges")} and/or 
{NODE.key.get_reference(phrase="nodes")} of a {GRAPH.key.get_reference(phrase="graph")}.

---

In a {GRAPH.key.get_reference(phrase="graph")} with three {NODE.key.get_reference(phrase="nodes")} connected in a
triangle, one {LABEL.key.get_reference(phrase="labeling")} assigns the {INTEGER.key.get_reference(phrase="integer")} 1 to the first
{NODE.key.get_reference(phrase="node")}, 2 to the second, and 3 to the third, while another assigns 0, 0, and 1. Each
assignment is a valid {LABEL.key.get_reference(phrase="labeling")}; whether it satisfies a given rule depends on the specific
{PROBLEM.key.get_reference(phrase="problem")}, such as requiring {ADJACENT.key.get_reference(phrase="adjacent")}
{NODE.key.get_reference(phrase="nodes")} to
receive different {LABEL.key.get_reference(phrase="labels")}.

:::question
What is graph labeling?
- A) Assigning {LABEL.key.get_reference(phrase="labels")}, traditionally {MATHEMATICS_INTEGER.key.get_reference(phrase="integers")}, to {EDGE.key.get_reference(phrase="edges")} and/or {NODE.key.get_reference(phrase="nodes")} of a {GRAPH.key.get_reference(phrase="graph")}
- B) Coloring a {GRAPH.key.get_reference(phrase="graph")}
- C) Counting a {GRAPH.key.get_reference(phrase="graph")}
- D) Drawing a {GRAPH.key.get_reference(phrase="graph")}
Correct: A
:::
"""


GRAPH_LABELING = _GraphLabeling(
    key=DefinitionKey(
        name="graph_labeling",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("graph labelling",),
)
