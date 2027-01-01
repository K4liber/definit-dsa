from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.adjacent import ADJACENT
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.iteration import ITERATION
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.sorting import SORTING


class _BubbleSort(Definition):
    plain_mentions = ("process",)

    def _get_content(self) -> str:
        return f"""
Bubble Sort is a {SORTING.key.get_reference()} {ALGORITHM.key.get_reference()} that repeatedly steps through a
{SEQUENCE.key.get_reference("sequence")}, compares {ADJACENT.key.get_reference(phrase="adjacent")}
{ITEM.key.get_reference(phrase="elements")} and swaps them if they are in the wrong
{ORDER.key.get_reference(phrase="order")}. This process is repeated
until the entire {SEQUENCE.key.get_reference("sequence")} is {SORTING.key.get_reference(phrase="sorted")}. Bubble
sort is simple but generally {EFFICIENCY.key.get_reference(phrase="inefficient")} for
large {INPUT_DATA.key.get_reference(phrase="inputs")}, as it repeatedly {ITERATION.key.get_reference(phrase="passes")}
over the
{SEQUENCE.key.get_reference(phrase="sequence")}.

---

{SORTING.key.get_reference(phrase="Sorting")} [3, 1, 2]:

{ITERATION.key.get_reference(phrase="Pass")} 1: 

compare 3,1 → swap → [1, 3, 2]

compare 3,2 → swap → [1, 2, 3]

{ITERATION.key.get_reference(phrase="Pass")} 2:

compare 1,2 → ok

compare 2,3 → ok  →  [1, 2, 3]  ✓

nothing swapped in this {ITERATION.key.get_reference(phrase="pass")}, so the
{SEQUENCE.key.get_reference("sequence")} is {SORTING.key.get_reference(phrase="sorted")}.

:::question
How does bubble sort {SORTING.key.get_reference(phrase="sort")} a {SEQUENCE.key.get_reference(phrase="sequence")}?
- A) By repeatedly comparing {ADJACENT.key.get_reference(phrase="adjacent")} {ITEM.key.get_reference(phrase="elements")} and swapping them when they are in the wrong {ORDER.key.get_reference(phrase="order")}
- B) By finding the minimum of the {SORTING.key.get_reference(phrase="unsorted")} part
- C) By dividing the {SEQUENCE.key.get_reference(phrase="sequence")} in half again and again
- D) By building a new {SEQUENCE.key.get_reference(phrase="sequence")} for every {ITERATION.key.get_reference(phrase="pass")}
Correct: A
:::
"""


BUBBLE_SORT = _BubbleSort(
    key=DefinitionKey(
        name="bubble_sort",
        field=FieldName.MATHEMATICS,
    )
)
