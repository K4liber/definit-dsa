from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.set import SET


class _FiniteSet(Definition):
    forms = ("finite",)

    def _get_content(self) -> str:
        return f"""
Finite set is a {SET.key.get_reference(phrase="set")} that has a finite number of
{ITEM.key.get_reference("elements")}. Informally, a finite set is a {SET.key.get_reference(phrase="set")} which one
could in principle count and finish counting.

---

(2, 4, 6, 8, 10) is a finite set with five {ITEM.key.get_reference("elements")}.

:::question
How many {ITEM.key.get_reference(phrase="items")} are in the finite {SET.key.get_reference(phrase="set")} (2, 4, 6)?
- A) 2
- B) 3
- C) 4
- D) No end
Correct: B
:::
"""


FINITE_SET = _FiniteSet(
    key=DefinitionKey(
        name="finite_set",
        field=FieldName.MATHEMATICS,
    )
)
