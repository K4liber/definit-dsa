from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.sorting import SORTING


class _SelectionSort(Definition):
    plain_mentions = ("process",)

    def _get_content(self) -> str:
        return f"""
SelectionSort is a {SORTING.key.get_reference()} {ALGORITHM.key.get_reference()} that
{SORTING.key.get_reference(phrase="sorts")} an {SEQUENCE.key.get_reference("sequence")} by repeatedly finding the
minimum (or maximum) {ITEM.key.get_reference(phrase="element")} from the {SORTING.key.get_reference(phrase="unsorted")} part and moving it to the beginning
(or end). This process is repeated until the entire {SEQUENCE.key.get_reference(phrase="sequence")} is
{SORTING.key.get_reference(phrase="sorted")}.

---

{SORTING.key.get_reference(phrase="Sort")} [4, 1, 3, 2] in ascending {ORDER.key.get_reference(phrase="order")}. At
each step, find the minimum of the
{SORTING.key.get_reference(phrase="unsorted")} part and
swap it into the next {SORTING.key.get_reference(phrase="sorted")} position:


[4, 1, 3, 2]; {SORTING.key.get_reference(phrase="unsorted")}: [4,1,3,2]; min=1 → swap with pos 0 → [1, 4, 3, 2]

[1, 4, 3, 2]; {SORTING.key.get_reference(phrase="unsorted")}: [4,3,2]; min=2 → swap with pos 1 → [1, 2, 3, 4]

[1, 2, 3, 4]; {SORTING.key.get_reference(phrase="unsorted")}: [3,4]; min=3 → already at pos 2 → [1, 2, 3, 4]

[1, 2, 3, 4]; {SORTING.key.get_reference(phrase="unsorted")}: [4]; single {ITEM.key.get_reference(phrase="element")} → done


{RESULT.key.get_reference(phrase="Result")}: [1, 2, 3, 4]

:::question
Using selection sort on the {SEQUENCE.key.get_reference(phrase="sequence")} [3, 1, 2], what {RESULT.key.get_reference(phrase="result")} follows after the first minimum is moved to the front?
- A) [1, 3, 2]
- B) [1, 2, 3]
- C) [3, 1, 2]
- D) [2, 1, 3]
Correct: A
:::
"""


SELECTION_SORT = _SelectionSort(
    key=DefinitionKey(
        name="selection sort",
        field=FieldName.MATHEMATICS,
    ),
)
