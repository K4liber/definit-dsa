from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.cycle import CYCLE
from definit_db.data.field.mathematics.depth_first_search import DEPTH_FIRST_SEARCH
from definit_db.data.field.mathematics.directed_graph import DIRECTED_GRAPH
from definit_db.data.field.mathematics.edge import EDGE
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.path import PATH


class _CycleDetection(Definition):
    plain_mentions = ("points",)

    def _get_content(self) -> str:
        return f"""
An {ALGORITHM.key.get_reference()} for determining whether a {GRAPH.key.get_reference()} contains a
{CYCLE.key.get_reference()}. The {ALGORITHM.key.get_reference(phrase="algorithm")} typically uses
{DEPTH_FIRST_SEARCH.key.get_reference("depth-first search")} to traverse the {GRAPH.key.get_reference(phrase="graph")}
while tracking visited {NODE.key.get_reference("nodes")} and the current {PATH.key.get_reference()}. If a
{NODE.key.get_reference(phrase="node")} is encountered that is already in the current
{PATH.key.get_reference(phrase="path")}, a {CYCLE.key.get_reference(phrase="cycle")} has been detected. Different
approaches are used for {DIRECTED_GRAPH.key.get_reference("directed")} versus {DIRECTED_GRAPH.key.get_reference(phrase="undirected")}
{GRAPH.key.get_reference(phrase="graphs")}.

---

{DIRECTED_GRAPH.key.get_reference("Directed graph")} {EDGE.key.get_reference(phrase="edges")}: A→B, B→C, C→A

  {DEPTH_FIRST_SEARCH.key.get_reference("DFS")} from A: visit A → visit B → visit C
  → C points back to A, which is already in the current {PATH.key.get_reference()} 
  → {CYCLE.key.get_reference()} detected ✓

Removing {EDGE.key.get_reference(phrase="edge")} C→A ({EDGE.key.get_reference(phrase="edges")}: A→B, B→C):
{DEPTH_FIRST_SEARCH.key.get_reference(phrase="DFS")} completes without revisiting any {NODE.key.get_reference("node")} 
  → no {CYCLE.key.get_reference()} ✓

:::question
How does cycle detection typically find a {CYCLE.key.get_reference(phrase="cycle")} in a {GRAPH.key.get_reference(phrase="graph")}?
- A) By counting the {NODE.key.get_reference(phrase="nodes")}
- B) By using {DEPTH_FIRST_SEARCH.key.get_reference(phrase="depth-first search")} and detecting a {NODE.key.get_reference(phrase="node")} already in the current {PATH.key.get_reference(phrase="path")}
- C) By counting {EDGE.key.get_reference(phrase="edges")}
- D) By removing all {NODE.key.get_reference(phrase="nodes")}
Correct: B
:::
"""


CYCLE_DETECTION = _CycleDetection(DefinitionKey(name="cycle detection", field=FieldName.MATHEMATICS))
