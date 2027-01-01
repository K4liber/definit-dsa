from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.label import LABEL
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.relation import RELATION


class _Edge(Definition):
    forms = (
        "directed edge",
        "edges",
        "links",
        "linked",
    )

    def _get_content(self) -> str:
        return f"""
An edge is a connection between two {NODE.key.get_reference(phrase="nodes")} that may have a direction.
It defines a {RELATION.key.get_reference(phrase="relationship")} between them.

---

Suppose two cities "A" and "B" are each a {NODE.key.get_reference(phrase="node")}. A road that runs 
directly between them is an edge: it links the two {NODE.key.get_reference(phrase="nodes")} and expresses 
the {RELATION.key.get_reference(phrase="relationship")} "is connected by road to".

:::question
In this example, what is the road between the two cities?
- A) Another {NODE.key.get_reference(phrase="node")}
- B) An edge: a connection between two {NODE.key.get_reference(phrase="nodes")} that defines a {RELATION.key.get_reference(phrase="relationship")} between them
- C) A {LABEL.key.get_reference(phrase="label")} of a city
- D) A {COLLECTION.key.get_reference(phrase="collection")} of cities
Correct: B
:::
"""


EDGE = _Edge(
    key=DefinitionKey(
        name="edge",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("link", "arc"),
)
