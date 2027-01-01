from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.base_case import BASE_CASE
from definit_db.data.field.mathematics.bottom_up_approach import BOTTOM_UP_APPROACH
from definit_db.data.field.mathematics.digit import DIGIT
from definit_db.data.field.mathematics.divide_and_conquer import DIVIDE_AND_CONQUER
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.merge import MERGE
from definit_db.data.field.mathematics.recursion import RECURSION
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.sorting import SORTING


class _MergeSort(Definition):
    def _get_content(self) -> str:
        return f"""
MergeSort is a {SORTING.key.get_reference()} {ALGORITHM.key.get_reference()} that uses a
{DIVIDE_AND_CONQUER.key.get_reference(phrase="divide and conquer")} approach: it divides the {INPUT_DATA.key.get_reference(phrase="input")}
{SEQUENCE.key.get_reference("sequence")} into
two halves, {RECURSION.key.get_reference("recursively")} {SORTING.key.get_reference(phrase="sorts")} each half, and then
{MERGE.key.get_reference("merges")} the two {SORTING.key.get_reference(phrase="sorted")} halves into a single
{SORTING.key.get_reference(phrase="sorted")} {SEQUENCE.key.get_reference("sequence")}.

---

{SORTING.key.get_reference(phrase="Sort")} [5, 2, 8, 1]:


Divide:


[5, 2, 8, 1] → [5, 2]  and  [8, 1]

[5, 2] → [5] and [2] ← {BASE_CASE.key.get_reference(phrase="base cases")}

[8, 1] → [8] and [1] ← {BASE_CASE.key.get_reference(phrase="base cases")}


{MERGE.key.get_reference(phrase="Merge")} ({BOTTOM_UP_APPROACH.key.get_reference(phrase="bottom-up")}):


[5] + [2]: 2 < 5 → take 2; take 5 → [2, 5]

[8] + [1]: 1 < 8 → take 1; take 8 → [1, 8]

[2, 5] + [1, 8]:

2 vs 1 → take 1 → [1]

2 vs 8 → take 2 → [1, 2]

5 vs 8 → take 5 → [1, 2, 5]

take 8 → [1, 2, 5, 8]


{RESULT.key.get_reference(phrase="Result")}: [1, 2, 5, 8]

:::question
How does merge sort work?
- A) It {MERGE.key.get_reference(phrase="merges")} the {SEQUENCE.key.get_reference(phrase="sequence")} without dividing it
- B) It divides the {INPUT_DATA.key.get_reference(phrase="input")} {SEQUENCE.key.get_reference(phrase="sequence")} into two halves, {RECURSION.key.get_reference(phrase="recursively")} {SORTING.key.get_reference(phrase="sorts")} each half, and {MERGE.key.get_reference(phrase="merges")} the {SORTING.key.get_reference(phrase="sorted")} halves
- C) It starts from the {BASE_CASE.key.get_reference(phrase="base cases")} without dividing the {INPUT_DATA.key.get_reference(phrase="input")}
- D) It reads {DIGIT.key.get_reference(phrase="digits")} one at a time
Correct: B
:::
"""


MERGE_SORT = _MergeSort(
    key=DefinitionKey(
        name="merge_sort",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["mergesort"],
)
