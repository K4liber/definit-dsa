from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.merge import MERGE
from definit_db.data.field.mathematics.output import OUTPUT
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.sorting import SORTING


class _PatienceSorting(Definition):
    plain_mentions = ("processes",)

    def _get_content(self) -> str:
        return f"""
Patience sorting is a {SORTING.key.get_reference(phrase="sorting")} {ALGORITHM.key.get_reference()} that processes a
{SEQUENCE.key.get_reference(phrase="sequence")} by dealing its {ITEM.key.get_reference(phrase="elements")} into piles:
each {ITEM.key.get_reference(phrase="element")} is placed on the leftmost pile whose top is greater than or equal to the
{ITEM.key.get_reference(phrase="element")}. If no such pile exists, a new pile is started. The piles are then {MERGE.key.get_reference(phrase="merged")} to
produce the {SORTING.key.get_reference(phrase="sorted")} {SEQUENCE.key.get_reference(phrase="sequence")}.

---

{SORTING.key.get_reference(phrase="Sort")} [5, 3, 4, 1, 2]:

Step 1 — Deal: place each {ITEM.key.get_reference(phrase="element")} on the leftmost pile whose top ≥ it; if none, start
a new pile.
Piles are {LIST.key.get_reference(phrase="listed")} bottom → top (rightmost entry is the top, the only value used for placement).


Place 5 → no piles → pile 1: [5] | tops: [5]

Place 3 → top 5 ≥ 3 → pile 1: [5, 3] | tops: [3]

Place 4 → top 3 < 4 → new pile 2: [4] | tops: [3, 4]

Place 1 → top 3 ≥ 1 → pile 1: [5, 3, 1] | tops: [1, 4]

Place 2 → top 1 < 2, top 4 ≥ 2  → pile 2: [4, 2] | tops: [1, 2]


Final piles:  pile 1: [5, 3, 1]   pile 2: [4, 2]


Step 2 — K-way {MERGE.key.get_reference(phrase="merge")}: repeatedly extract the smallest top across all piles into
the {OUTPUT.key.get_reference(phrase="output")}.


tops [1, 2] → pop 1 from pile 1 → [1] pile 1: [5, 3] | tops: [3, 2]

tops [3, 2] → pop 2 from pile 2 → [1, 2] | pile 2: [4] | tops: [3, 4]

tops [3, 4] → pop 3 from pile 1 → [1, 2, 3] | pile 1: [5] | tops: [5, 4]

tops [5, 4] → pop 4 from pile 2 → [1, 2, 3, 4] | pile 2: [] | tops: [5, -]

tops [5, -] → pop 5 from pile 1 → [1, 2, 3, 4, 5]


{RESULT.key.get_reference(phrase="Result")}: [1, 2, 3, 4, 5]  ✓

:::question
How does patience sorting {SORTING.key.get_reference(phrase="sort")} a {SEQUENCE.key.get_reference(phrase="sequence")}?
- A) By swapping pairs of {ITEM.key.get_reference(phrase="elements")}
- B) By dealing {ITEM.key.get_reference(phrase="elements")} into piles — each on the leftmost pile whose top is greater than or equal to it — then {MERGE.key.get_reference(phrase="merging")} the piles
- C) By finding the minimum repeatedly
- D) By dividing into buckets
Correct: B
:::
"""


PATIENCE_SORTING = _PatienceSorting(
    key=DefinitionKey(
        name="Patience sorting",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["patience sort"],
)
