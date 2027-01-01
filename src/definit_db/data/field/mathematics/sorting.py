from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.relation import RELATION
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.set import SET


class _Sorting(Definition):
    forms = (
        "ordering",
        "orderings",
        "sorted",
        "sorts",
        "unsorted",
    )

    plain_mentions = ("process",)

    def _get_content(self) -> str:
        return f"""
Sorting is an {ALGORITHM.key.get_reference(phrase="algorithmic")} process that arranges the 
{ITEM.key.get_reference(phrase="elements")} of a {SEQUENCE.key.get_reference(phrase="sequence")} or 
{SET.key.get_reference(phrase="set")} in a certain {ORDER.key.get_reference(phrase="order")}, typically according to
a specified 
{RELATION.key.get_reference(phrase="relation")} (such as ascending or descending). 

---

Given the {SEQUENCE.key.get_reference(phrase="sequence")} [4, 1, 7, 2, 9, 3], sorting by the ascending
{RELATION.key.get_reference(phrase="relation")} (each {ITEM.key.get_reference(phrase="element")} ≤ the next) produces:

[4, 1, 7, 2, 9, 3]  →  [1, 2, 3, 4, 7, 9]

The {RELATION.key.get_reference(phrase="relation")} defines the {ORDER.key.get_reference(phrase="order")} — the same
{SEQUENCE.key.get_reference(phrase="sequence")} sorted by the descending {RELATION.key.get_reference(phrase="relation")}
gives:

[4, 1, 7, 2, 9, 3]  →  [9, 7, 4, 3, 2, 1]

:::question
The {SEQUENCE.key.get_reference(phrase="sequence")} `[3, 1, 2]` is changed to `[1, 2, 3]` using the ascending {RELATION.key.get_reference(phrase="relation")}. Which option describes this process?
- A) Arranges them in a certain {ORDER.key.get_reference(phrase="order")} according to a specified {RELATION.key.get_reference(phrase="relation")}, such as ascending
- B) Removes duplicates
- C) Reverses them
- D) Shuffles them randomly
Correct: A
:::
"""


SORTING = _Sorting(
    key=DefinitionKey(
        name="sorting",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["sort"],
)
