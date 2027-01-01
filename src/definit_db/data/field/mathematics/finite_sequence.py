from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _FiniteSequence(Definition):
    plain_mentions = ("finite",)

    def _get_content(self) -> str:
        return f"""
A {SEQUENCE.key.get_reference(phrase="sequence")} that has a finite number of
{OBJECT.key.get_reference(phrase="objects")}. Informally, a finite sequence is a
{SEQUENCE.key.get_reference(phrase="sequence")} which one could in
principle count and finish counting.

---

(2, 4, 6, 8, 10) is a finite sequence with five {ITEM.key.get_reference(phrase="elements")}.

:::question
How many {ITEM.key.get_reference(phrase="items")} are in the finite {SEQUENCE.key.get_reference(phrase="sequence")} (1, 3, 5, 7)?
- A) 3
- B) 4
- C) 5
- D) No end
Correct: B
:::
"""


FINITE_SEQUENCE = _FiniteSequence(
    key=DefinitionKey(
        name="finite_sequence",
        field=FieldName.MATHEMATICS,
    )
)
