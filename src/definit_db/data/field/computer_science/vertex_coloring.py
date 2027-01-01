from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.graph_coloring import GRAPH_COLORING
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.label import LABEL
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.path import PATH


class _VertexColoring(Definition):
    plain_mentions = ("type",)

    def _get_content(self) -> str:
        return f"""
A specific type of {GRAPH_COLORING.key.get_reference(phrase="graph coloring")} where the goal is to ensure that 
no two {NODE.key.get_reference(phrase="nodes")} joined by an {EDGE.key.get_reference(phrase="edge")} share the same 
color.

---

In a triangle with {NODE.key.get_reference(phrase="nodes")} A, B, and C, each pair is joined by an
{EDGE.key.get_reference(phrase="edge")}, so all three need different colors: A red, B green, C blue. In a
{PATH.key.get_reference(phrase="path")} A-B-C,
only A-B and B-C are joined by {EDGE.key.get_reference(phrase="edges")}, so A and C can share a color: A red, B green, C
red.

:::question
In this example, why can A and C share a color in the {PATH.key.get_reference(phrase="path")} A-B-C?
- A) Because they are not joined by an {EDGE.key.get_reference(phrase="edge")}
- B) Because they have the same {LABEL.key.get_reference(phrase="label")}
- C) Because the {PATH.key.get_reference(phrase="path")} has three {NODE.key.get_reference(phrase="nodes")}
- D) They cannot
Correct: A
:::
"""


VERTEX_COLORING = _VertexColoring(
    key=DefinitionKey(
        name="vertex_coloring",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["graph coloring"],
)
