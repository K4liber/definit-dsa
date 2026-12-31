from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.graph.cycle import CYCLE


class _Acyclic(Definition):
    def _get_content(self) -> str:
        return f"""
Something is acyclic if it contains no {CYCLE.key.get_reference(phrase="cycles")}.

---

A → B → C is acyclic. Adding C → A creates the {CYCLE.key.get_reference(phrase="cycle")}
A → B → C → A, so it is no longer acyclic.
"""


ACYCLIC = _Acyclic(
    key=DefinitionKey(
        name="acyclic",
        field=FieldName.MATHEMATICS,
    ),
)
