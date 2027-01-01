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
In this example, what makes (2, 4, 6, 8, 10) a finite {SEQUENCE.key.get_reference(phrase="sequence")}?
- A) Its {ITEM.key.get_reference(phrase="elements")} are even numbers
- B) It has no {ORDER.key.get_reference(phrase="order")}
- C) It contains repetitions
- D) It has a finite number of {OBJECT.key.get_reference(phrase="objects")}: one could in principle count them and finish counting
Correct: D
:::
"""


FINITE_SEQUENCE = _FiniteSequence(
    key=DefinitionKey(
        name="finite_sequence",
        field=FieldName.MATHEMATICS,
    )
)
