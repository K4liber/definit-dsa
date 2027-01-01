from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.directed_acyclic_graph import DIRECTED_ACYCLIC_GRAPH
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.sorting import SORTING


class _TopologicalSort(Definition):
    plain_mentions = ("linear",)

    def _get_content(self) -> str:
        return f"""
Topological Sort is a {SORTING.key.get_reference()} {ALGORITHM.key.get_reference()} applied to a
{DIRECTED_ACYCLIC_GRAPH.key.get_reference(phrase="directed acyclic graph")}. It produces a linear
{SORTING.key.get_reference(phrase="ordering")} of the {GRAPH.key.get_reference(phrase="graph")}'s
{NODE.key.get_reference("nodes")} such that for every
{EDGE.key.get_reference(phrase="directed edge")} (u, v), u comes before v in the
{SORTING.key.get_reference(phrase="ordering")}.

---

Given a {DIRECTED_ACYCLIC_GRAPH.key.get_reference(phrase="DAG")} with {NODE.key.get_reference("nodes")} 
A, B, C, D and {EDGE.key.get_reference("edges")} A→B, A→C, B→D, C→D:

One valid topological ordering is [A, B, C, D].

Another valid topological ordering is [A, C, B, D].

Both place A first (it has no incoming {EDGE.key.get_reference(phrase="edge")}) and D last (it depends on both B and C).

:::question
For a {DIRECTED_ACYCLIC_GRAPH.key.get_reference(phrase="DAG")} with {NODE.key.get_reference(phrase="nodes")} W, X, Y, Z and {EDGE.key.get_reference(phrase="edges")} W→X, W→Y, X→Z, Y→Z, which {SORTING.key.get_reference(phrase="ordering")} is valid?
- A) Z, Y, X, W
- B) X, W, Z, Y
- C) W, X, Y, Z
- D) Y, Z, W, X
Correct: C
:::
"""


TOPOLOGICAL_SORT = _TopologicalSort(
    key=DefinitionKey(
        name="topological_sort",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["topological ordering", "topological sorting", "topsort"],
)
