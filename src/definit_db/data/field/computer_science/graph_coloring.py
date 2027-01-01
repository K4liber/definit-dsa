from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.graph_labeling import GRAPH_LABELING
from definit_db.data.field.computer_science.special_case import SPECIAL_CASE
from definit_db.data.field.mathematics.constraint import CONSTRAINT
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.label import LABEL
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.solution import SOLUTION


class _GraphColoring(Definition):
    def _get_content(self) -> str:
        return f"""
A {SPECIAL_CASE.key.get_reference(phrase="special case")} of
{GRAPH_LABELING.key.get_reference(phrase="graph labeling")} where the 
{LABEL.key.get_reference(phrase="labels")} are colors. The specific rule that the colors must satisfy — such as 
requiring connected {ITEM.key.get_reference("elements")} to differ — defines the particular variant of the 
{PROBLEM.key.get_reference(phrase="problem")}.

---

Assigning the colors red, green, and blue to the three {NODE.key.get_reference(phrase="nodes")} of a triangle gives a
coloring. Whether it is a valid {SOLUTION.key.get_reference(phrase="solution")} depends on the rule: one variant may
require that any two {NODE.key.get_reference(phrase="nodes")} joined by an {EDGE.key.get_reference(phrase="edge")}
receive different colors, while another may impose no such {CONSTRAINT.key.get_reference(phrase="constraint")}.

:::question
{NODE.key.get_reference(phrase="Nodes")} joined by an {EDGE.key.get_reference(phrase="edge")} receive different colors. Which option explains why this is graph coloring rather than arbitrary {LABEL.key.get_reference(phrase="labeling")}?
- A) It uses numbers
- B) The {LABEL.key.get_reference(phrase="labels")} are colors and must satisfy a specific rule, such as connected {ITEM.key.get_reference(phrase="elements")} differing
- C) It applies only to {NODE.key.get_reference(phrase="nodes")} without {EDGE.key.get_reference(phrase="edges")}
- D) It has no rule
Correct: B
:::
"""


GRAPH_COLORING = _GraphColoring(
    key=DefinitionKey(
        name="graph_coloring",
        field=FieldName.COMPUTER_SCIENCE,
    )
)
