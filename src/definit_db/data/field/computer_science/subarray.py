from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.array import ARRAY
from definit_db.data.field.mathematics.adjacent import ADJACENT
from definit_db.data.field.mathematics.index import INDEX
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.subsequence import SUBSEQUENCE


class _Subarray(Definition):
    def _get_content(self) -> str:
        return f"""
A contiguous {SUBSEQUENCE.key.get_reference(phrase="subsequence")} of an 
{ARRAY.key.get_reference(phrase="array")} A of length n. A subarray is determined by two 
{INDEX.key.get_reference(phrase="indices")} l and r with 0 <= l <= r < n, and contains exactly the 
{ITEM.key.get_reference(phrase="elements")} A[l], A[l+1], ..., A[r] in their original
{ORDER.key.get_reference(phrase="order")}.

---

For example, [2, 3, 4] is a subarray of [1, 2, 3, 4, 5], while [1, 3, 5] is not because its 
{ITEM.key.get_reference(phrase="elements")} are not {ADJACENT.key.get_reference(phrase="adjacent")} in the original
{ARRAY.key.get_reference(phrase="array")}.

:::question
In this example, why is [1, 3, 5] not a subarray of [1, 2, 3, 4, 5]?
- A) Because it is too short
- B) Because 5 is too large
- C) Because its {ITEM.key.get_reference(phrase="elements")} are not {ADJACENT.key.get_reference(phrase="adjacent")} in the original {ARRAY.key.get_reference(phrase="array")}: a subarray is a contiguous {SUBSEQUENCE.key.get_reference(phrase="subsequence")}
- D) Because its {ITEM.key.get_reference(phrase="elements")} are in reverse {ORDER.key.get_reference(phrase="order")}
Correct: C
:::
"""


SUBARRAY = _Subarray(
    key=DefinitionKey(
        name="subarray",
        field=FieldName.COMPUTER_SCIENCE,
    )
)
