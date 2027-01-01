from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.heuristic import HEURISTIC
from definit_db.data.field.mathematics.path import PATH


class _AdmissibleHeuristic(Definition):
    forms = ("admissible",)

    plain_mentions = ("point",)

    def _get_content(self) -> str:
        return f"""
A {HEURISTIC.key.get_reference(phrase="heuristic")} that estimates the remaining cost to a goal is admissible if
it never gives a value above the minimum possible remaining cost.

---

If the shortest {PATH.key.get_reference(phrase="path")} to the goal has length 8, an estimate of 6 is allowed but
9 is not. The rule must hold at every starting point.

:::question
A {HEURISTIC.key.get_reference(phrase="heuristic")} is admissible when it never estimates above the minimum possible remaining cost. If the shortest {PATH.key.get_reference(phrase="path")} to the goal has length 10, which estimate is allowed?
- A) 6
- B) 7
- C) 9
- D) 11
Correct: B
:::
"""


ADMISSIBLE_HEURISTIC = _AdmissibleHeuristic(
    key=DefinitionKey(name="admissible heuristic", field=FieldName.MATHEMATICS),
)
