from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.adjacent import ADJACENT
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.node import NODE


class _AdjacencyList(Definition):
    def _get_content(self) -> str:
        return f"""
An adjacency list is a way of representing a {GRAPH.key.get_reference(phrase="graph")} as a
{COLLECTION.key.get_reference()} of {LIST.key.get_reference(phrase="lists")}. Each
{LIST.key.get_reference(phrase="list")} corresponds to a {NODE.key.get_reference(phrase="node")} in the
{GRAPH.key.get_reference(phrase="graph")} and contains a {LIST.key.get_reference(phrase="list")} of its
{ADJACENT.key.get_reference(phrase="adjacent")}
{NODE.key.get_reference(phrase="nodes")}.

---

Take a {GRAPH.key.get_reference(phrase="graph")} of three cities "A", "B", and "C" with the 
{EDGE.key.get_reference(phrase="edges")} "A-B" and "B-C". Its adjacency list {STORAGE.key.get_reference(phrase="stores")}, for each 
{NODE.key.get_reference(phrase="node")}, the {NODE.key.get_reference(phrase="nodes")} it directly connects to:

A: [B]

B: [A, C]

C: [B]

:::question
How does an adjacency list represent a {GRAPH.key.get_reference(phrase="graph")}?
- A) As a single {COLLECTION.key.get_reference(phrase="collection")} of {NODE.key.get_reference(phrase="nodes")}
- B) As a single {LIST.key.get_reference(phrase="list")} of {EDGE.key.get_reference(phrase="edges")}
- C) As a {COLLECTION.key.get_reference(phrase="collection")} of {LIST.key.get_reference(phrase="lists")}: each {LIST.key.get_reference(phrase="list")} corresponds to a {NODE.key.get_reference(phrase="node")} and contains its {ADJACENT.key.get_reference(phrase="adjacent")} {NODE.key.get_reference(phrase="nodes")}
- D) As a single {LIST.key.get_reference(phrase="list")} of {NODE.key.get_reference(phrase="nodes")}
Correct: C
:::
"""


ADJACENCY_LIST = _AdjacencyList(
    key=DefinitionKey(
        name="adjacency_list",
        field=FieldName.MATHEMATICS,
    )
)
