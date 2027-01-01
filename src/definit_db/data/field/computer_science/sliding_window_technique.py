from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.array import ARRAY
from definit_db.data.field.computer_science.subarray import SUBARRAY
from definit_db.data.field.computer_science.substring import SUBSTRING
from definit_db.data.field.computer_science.two_pointers_technique import TWO_POINTERS_TECHNIQUE
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.boundary import BOUNDARY
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.condition import CONDITION
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.sorting import SORTING
from definit_db.data.field.mathematics.window import WINDOW


class _SlidingWindowTechnique(Definition):
    plain_mentions = ("processing",)

    def _get_content(self) -> str:
        return f"""
The sliding window technique is an {ALGORITHM.key.get_reference(phrase="algorithmic")} pattern for processing a
{SEQUENCE.key.get_reference(phrase="sequence")} by maintaining a contiguous {WINDOW.key.get_reference(phrase="window")},
often a {SUBARRAY.key.get_reference(phrase="subarray")} or {SUBSTRING.key.get_reference(phrase="substring")}, and moving
its {BOUNDARY.key.get_reference(phrase="boundaries")} as the {COMPUTATION.key.get_reference(phrase="computation")}
proceeds. It is commonly implemented as a specialized
{TWO_POINTERS_TECHNIQUE.key.get_reference(phrase="two pointers technique")}: one
{BOUNDARY.key.get_reference(phrase="boundary")} expands the {WINDOW.key.get_reference(phrase="window")} to include new
{ITEM.key.get_reference(phrase="elements")}, while the other {BOUNDARY.key.get_reference(phrase="boundary")} contracts
it when the current {WINDOW.key.get_reference(phrase="window")} no longer satisfies a required
{CONDITION.key.get_reference(phrase="condition")}.

---

To find the largest sum of any length-3 {SUBARRAY.key.get_reference(phrase="subarray")} in the
{ARRAY.key.get_reference(phrase="array")} [2, 1, 5, 1, 3, 2], a {WINDOW.key.get_reference(phrase="window")} 
of size 3 slides one position at a time:

- {WINDOW.key.get_reference(phrase="window")} [2, 1, 5]: sum = 8

- {WINDOW.key.get_reference(phrase="window")} [1, 5, 1]: sum = 7

- {WINDOW.key.get_reference(phrase="window")} [5, 1, 3]: sum = 9

- {WINDOW.key.get_reference(phrase="window")} [1, 3, 2]: sum = 6

The maximum sum is 9, from the {SUBARRAY.key.get_reference(phrase="subarray")} [5, 1, 3]. At each step the
{WINDOW.key.get_reference(phrase="window")} drops its leftmost value and adds the next value on the right, so each sum
is updated from the previous one instead of {COMPUTATION.key.get_reference(phrase="recomputed")}.

:::question
A length-3 {WINDOW.key.get_reference(phrase="window")} moves from `[2, 1, 5]` to `[1, 5, 1]`. Which option describes what the technique maintains?
- A) A fixed file
- B) A {SORTING.key.get_reference(phrase="sorted")} copy
- C) A single {ITEM.key.get_reference(phrase="element")}
- D) A contiguous {WINDOW.key.get_reference(phrase="window")} whose {BOUNDARY.key.get_reference(phrase="boundaries")} move as the {COMPUTATION.key.get_reference(phrase="computation")} proceeds
Correct: D
:::
"""


SLIDING_WINDOW_TECHNIQUE = _SlidingWindowTechnique(
    key=DefinitionKey(
        name="sliding window technique",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["sliding window"],
)
