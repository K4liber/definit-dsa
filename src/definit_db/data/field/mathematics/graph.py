from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.relation import RELATION


class _Graph(Definition):
    forms = ("graphs",)

    plain_mentions = (
        "model",
        "types",
    )

    def _get_content(self) -> str:
        return f"""
Graphs are used to model pairwise {RELATION.key.get_reference(phrase="relations")} between 
{OBJECT.key.get_reference(phrase="objects")}. A graph is made up of {NODE.key.get_reference(phrase="nodes")} and 
{EDGE.key.get_reference(phrase="edges")}. Graphs can represent various types of {RELATION.key.get_reference(phrase="relationships")} in different fields.

---

Consider three cities "A", "B", and "C", each a {NODE.key.get_reference(phrase="node")}. The roads "A-B" and "B-C" are
{EDGE.key.get_reference(phrase="edges")}. Together these {NODE.key.get_reference(phrase="nodes")} and
{EDGE.key.get_reference(phrase="edges")} form a graph that captures the {RELATION.key.get_reference(phrase="relation")}
"is connected by road to"
across all three cities.

:::question
In this example, what do the {NODE.key.get_reference(phrase="nodes")} and {EDGE.key.get_reference(phrase="edges")} together form?
- A) A single {NODE.key.get_reference(phrase="node")}
- B) A {COLLECTION.key.get_reference(phrase="collection")} of roads without cities
- C) A graph that captures the {RELATION.key.get_reference(phrase="relation")} "is connected by road to" across all three cities
- D) An {OBJECT.key.get_reference(phrase="object")} without any connections
Correct: C
:::
"""


GRAPH = _Graph(
    key=DefinitionKey(
        name="graph",
        field=FieldName.MATHEMATICS,
    )
)
