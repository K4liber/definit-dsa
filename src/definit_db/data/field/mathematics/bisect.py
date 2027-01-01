from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.binary_search import BINARY_SEARCH
from definit_db.data.field.mathematics.index import INDEX
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.sorting import SORTING


class _Bisect(Definition):
    def _get_content(self) -> str:
        return f"""
Bisect is a {BINARY_SEARCH.key.get_reference(phrase="binary search")} technique that finds the
{INDEX.key.get_reference(phrase="index")} where a value should be inserted into a
{SORTING.key.get_reference(phrase="sorted")}
{SEQUENCE.key.get_reference(phrase="sequence")} while preserving the {ORDER.key.get_reference(phrase="order")} of the
{SEQUENCE.key.get_reference(phrase="sequence")}. It can return the leftmost or rightmost valid insertion position when
equal values are already present.

---

{SEQUENCE.key.get_reference("Sequence")}: [1, 3, 5, 7, 9]

  bisect(4) → {INDEX.key.get_reference("index")} 2  (insert between 3 and 5)

{SEQUENCE.key.get_reference("Sequence")}: [1, 3, 5, 5, 7]

  bisect_left(5)  → {INDEX.key.get_reference("index")} 2  (leftmost position before existing 5s)
  bisect_right(5) → {INDEX.key.get_reference("index")} 4  (rightmost position after existing 5s)

:::question
On the {SORTING.key.get_reference(phrase="sorted")} {SEQUENCE.key.get_reference(phrase="sequence")} [1, 3, 5, 7, 9], what does bisect(4) return?
- A) {INDEX.key.get_reference(phrase="Index")} 0
- B) {INDEX.key.get_reference(phrase="Index")} 4
- C) The value 4
- D) {INDEX.key.get_reference(phrase="Index")} 2, the position between 3 and 5 where 4 should be inserted
Correct: D
:::
"""


BISECT = _Bisect(
    key=DefinitionKey(
        name="bisect",
        field=FieldName.MATHEMATICS,
    ),
    aliases=("binary insertion",),
)
