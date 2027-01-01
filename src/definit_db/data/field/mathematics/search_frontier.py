from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.adjacent import ADJACENT
from definit_db.data.field.mathematics.graph import GRAPH
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.set import SET


class _SearchFrontier(Definition):
    forms = ("frontier", "frontiers")

    def _get_content(self) -> str:
        return f"""
The frontier of a {GRAPH.key.get_reference(phrase="graph")} search is the {SET.key.get_reference(phrase="set")}
of {NODE.key.get_reference(phrase="nodes")} already discovered but still waiting to have their
{ADJACENT.key.get_reference(phrase="neighbors")} explored.

---

If the search starts at A and finds B and C while exploring A, the frontier now contains B and C.

:::question
A search starts at A and finds B and C. It then explores B and finds D, while C still waits. Which {NODE.key.get_reference(phrase="nodes")} are now in the frontier?
- A) B and C
- B) C and D
- C) A, B, and C
- D) D only
Correct: B
:::
"""


SEARCH_FRONTIER = _SearchFrontier(
    key=DefinitionKey(name="search frontier", field=FieldName.MATHEMATICS),
)
