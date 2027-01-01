from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.divide_and_conquer import DIVIDE_AND_CONQUER
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.partition_pivot import PARTITION_PIVOT
from definit_db.data.field.mathematics.partitioning import PARTITIONING
from definit_db.data.field.mathematics.recursion import RECURSION
from definit_db.data.field.mathematics.sorting import SORTING
from definit_db.data.field.mathematics.subsequence import SUBSEQUENCE


class _QuickSort(Definition):
    def _get_content(self) -> str:
        return f"""
QuickSort is a {SORTING.key.get_reference()} {ALGORITHM.key.get_reference()} that uses a
{DIVIDE_AND_CONQUER.key.get_reference(phrase="divide and conquer")} approach to {SORTING.key.get_reference(phrase="sort")}
{ITEM.key.get_reference("elements")}. It selects a '{PARTITION_PIVOT.key.get_reference(phrase="pivot")}'
{ITEM.key.get_reference(phrase="element")}, {PARTITIONING.key.get_reference(phrase="partitions")} the
other {ITEM.key.get_reference(phrase="elements")} into two {SUBSEQUENCE.key.get_reference("sub-sequences")} according to
whether they are less than or greater than the {PARTITION_PIVOT.key.get_reference(phrase="pivot")}, and then
{RECURSION.key.get_reference("recursively")}
{SORTING.key.get_reference(phrase="sorts")} the {SUBSEQUENCE.key.get_reference(phrase="sub-sequences")}.

---

{SORTING.key.get_reference(phrase="Sort")} [3, 1, 4, 2] by always choosing the last
{ITEM.key.get_reference(phrase="element")} as the {PARTITION_PIVOT.key.get_reference(phrase="pivot")}:


[3, 1, 4, 2]  {PARTITION_PIVOT.key.get_reference(phrase="pivot")} = 2

left  (< 2): [1]

right (> 2): [3, 4]


{RECURSION.key.get_reference(phrase="Recursively")} {SORTING.key.get_reference(phrase="sort")} [1]:

single {ITEM.key.get_reference(phrase="element")} → already {SORTING.key.get_reference(phrase="sorted")}: [1]


{RECURSION.key.get_reference(phrase="Recursively")} {SORTING.key.get_reference(phrase="sort")} [3, 4]:
{PARTITION_PIVOT.key.get_reference(phrase="pivot")} = 4

left  (< 4): [3]

right (> 4): []

single {ITEM.key.get_reference(phrase="elements")} → already {SORTING.key.get_reference(phrase="sorted")}

combine: [3] + [4] = [3, 4]


Combine all:  [1] + [2] + [3, 4]  =  [1, 2, 3, 4]

:::question
How does quicksort {SORTING.key.get_reference(phrase="sort")} {ITEM.key.get_reference(phrase="elements")}?
- A) By swapping pairs of {ITEM.key.get_reference(phrase="elements")}
- B) By building a {SUBSEQUENCE.key.get_reference(phrase="subsequence")} for every {ITEM.key.get_reference(phrase="element")}
- C) By dealing into piles
- D) By selecting a {PARTITION_PIVOT.key.get_reference(phrase="pivot")} {ITEM.key.get_reference(phrase="element")}, {PARTITIONING.key.get_reference(phrase="partitioning")} the others into those less than and greater than it, and {RECURSION.key.get_reference(phrase="recursively")} {SORTING.key.get_reference(phrase="sorting")} the {SUBSEQUENCE.key.get_reference(phrase="sub-sequences")}
Correct: D
:::
"""


QUICK_SORT = _QuickSort(
    key=DefinitionKey(
        name="quick_sort",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["quicksort", "partition-exchange sort"],
)
