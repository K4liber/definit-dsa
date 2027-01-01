from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.disjoint_sets import DISJOINT_SETS
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.set import SET


class _BipartiteGraph(Definition):
    forms = ("bipartite",)

    def _get_content(self) -> str:
        return f"""
A {GRAPH.key.get_reference(phrase="graph")} whose {NODE.key.get_reference(phrase="nodes")} can be divided into two
{DISJOINT_SETS.key.get_reference(phrase="disjoint sets")} such that every {EDGE.key.get_reference(phrase="edge")}
connects a
{NODE.key.get_reference(phrase="node")} in one {SET.key.get_reference(phrase="set")} to a
{NODE.key.get_reference(phrase="node")} in the other {SET.key.get_reference(phrase="set")}. In other words, there are no
{EDGE.key.get_reference(phrase="edges")} connecting {NODE.key.get_reference(phrase="nodes")} within the same
{SET.key.get_reference(phrase="set")}.

---

Consider students "S1", "S2" and clubs "C1", "C2", each a {NODE.key.get_reference(phrase="node")}. 
Put the students in one {SET.key.get_reference(phrase="set")} and the clubs in another. Every 
{EDGE.key.get_reference(phrase="edge")} {EDGE.key.get_reference(phrase="links")} a student to a club they belong to
(for example "S1-C1" 
and "S2-C1"), and never one student to another. This {GRAPH.key.get_reference(phrase="graph")} is bipartite.

:::question
In this example, why is this {GRAPH.key.get_reference(phrase="graph")} bipartite?
- A) Because its {NODE.key.get_reference(phrase="nodes")} can be divided into two {DISJOINT_SETS.key.get_reference(phrase="disjoint sets")}, students and clubs, such that every {EDGE.key.get_reference(phrase="edge")} connects a {NODE.key.get_reference(phrase="node")} in one {SET.key.get_reference(phrase="set")} to a {NODE.key.get_reference(phrase="node")} in the other {SET.key.get_reference(phrase="set")}
- B) Because it has exactly two {NODE.key.get_reference(phrase="nodes")}
- C) Because every {EDGE.key.get_reference(phrase="edge")} connects two students
- D) Because every {NODE.key.get_reference(phrase="node")} has the same {SET.key.get_reference(phrase="set")} of {EDGE.key.get_reference(phrase="edges")}
Correct: A
:::
"""


BIPARTITE_GRAPH = _BipartiteGraph(
    key=DefinitionKey(
        name="bipartite_graph",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("bigraph",),
)
