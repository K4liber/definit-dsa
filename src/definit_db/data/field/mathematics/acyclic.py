from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.cycle import CYCLE
from definit_db.data.field.mathematics.distinctness import DISTINCTNESS
from definit_db.data.field.mathematics.node import NODE
from definit_db.data.field.mathematics.path import PATH


class _Acyclic(Definition):
    def _get_content(self) -> str:
        return f"""
Something is acyclic if it contains no {CYCLE.key.get_reference(phrase="cycles")}.

---

A → B → C is acyclic. Adding C → A creates the {CYCLE.key.get_reference(phrase="cycle")}
A → B → C → A, so it is no longer acyclic.

:::question
A → B → C contains no {CYCLE.key.get_reference(phrase="cycles")}. What happens when C → A is added?
- A) It creates the {CYCLE.key.get_reference(phrase="cycle")} A → B → C → A, so it is no longer acyclic
- B) It stays acyclic
- C) It removes every {CYCLE.key.get_reference(phrase="cycle")}
- D) It becomes a {PATH.key.get_reference(phrase="path")} whose {NODE.key.get_reference(phrase="nodes")} are all {DISTINCTNESS.key.get_reference(phrase="distinct")}
Correct: A
:::
"""


ACYCLIC = _Acyclic(
    key=DefinitionKey(
        name="acyclic",
        field=FieldName.MATHEMATICS,
    ),
)
