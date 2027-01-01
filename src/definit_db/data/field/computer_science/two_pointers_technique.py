from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.array import ARRAY
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.in_place_algorithm import IN_PLACE_ALGORITHM
from definit_db.data.field.computer_science.pointer import POINTER
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.big_o_notation import BIG_O_NOTATION
from definit_db.data.field.mathematics.condition import CONDITION
from definit_db.data.field.mathematics.index import INDEX
from definit_db.data.field.mathematics.iteration import ITERATION
from definit_db.data.field.mathematics.loop import LOOP
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.randomness import RANDOMNESS
from definit_db.data.field.mathematics.reduction import REDUCTION
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.sorting import SORTING
from definit_db.data.field.mathematics.space_complexity import SPACE_COMPLEXITY
from definit_db.data.field.mathematics.time_complexity import TIME_COMPLEXITY


class _TwoPointersTechnique(Definition):
    plain_mentions = (
        "based",
        "solving",
    )

    def _get_content(self) -> str:
        return f"""
A {PROBLEM.key.get_reference(phrase="problem")}-solving {ALGORITHM.key.get_reference(phrase="algorithmic")} approach
used on a {SEQUENCE.key.get_reference(phrase="sequence")} (typically an {ARRAY.key.get_reference(phrase="array")}) that
maintains two {POINTER.key.get_reference(phrase="pointers")} (or {INDEX.key.get_reference(phrase="indices")}) which
traverse the {DATA.key.get_reference(phrase="data")} simultaneously. The {POINTER.key.get_reference(phrase="pointers")}
commonly start at opposite ends and move toward each other, or move in the same direction at different speeds (a "fast"
and "slow" {POINTER.key.get_reference(phrase="pointer")}). Each {ITERATION.key.get_reference(phrase="iteration")} of the
{LOOP.key.get_reference(phrase="loop")} advances one or both {POINTER.key.get_reference(phrase="pointers")} based on a
{CONDITION.key.get_reference(phrase="condition")} until they meet or the target configuration is found. It is an
{IN_PLACE_ALGORITHM.key.get_reference(phrase="in-place algorithm")} that typically
{REDUCTION.key.get_reference(phrase="reduces")} a {PROBLEM.key.get_reference(phrase="problem")} requiring nested
{ITERATION.key.get_reference(phrase="iteration")} from a {TIME_COMPLEXITY.key.get_reference(phrase="time complexity")}
of {BIG_O_NOTATION.key.get_reference(phrase="O(n^2)")} to {BIG_O_NOTATION.key.get_reference(phrase="O(n)")} while
maintaining a {SPACE_COMPLEXITY.key.get_reference(phrase="space complexity")} of
{BIG_O_NOTATION.key.get_reference(phrase="O(1)")}.

---

To find two values in a {SORTING.key.get_reference(phrase="sorted")} {ARRAY.key.get_reference(phrase="array")} that sum
to a target, one {POINTER.key.get_reference(phrase="pointer")} starts at the left end and another at the right end.
Their values are added together: if the sum is too small, the left {POINTER.key.get_reference(phrase="pointer")}
advances rightward to a larger value; if too large, the right {POINTER.key.get_reference(phrase="pointer")} moves
leftward to a smaller value. On the {ARRAY.key.get_reference(phrase="array")} [1, 2, 3, 4, 6, 8] searching for a sum
of 10, the {POINTER.key.get_reference(phrase="pointers")} skip past the 1, then settle on 2 and 8, the pair whose sum
equals the target.

:::question
In the two {POINTER.key.get_reference(phrase="pointers")} technique on an {ARRAY.key.get_reference(phrase="array")}, where do the {POINTER.key.get_reference(phrase="pointers")} commonly start?
- A) Both at the middle
- B) At opposite ends moving toward each other, or at different speeds in the same direction
- C) Both at the end
- D) At {RANDOMNESS.key.get_reference(phrase="random")} positions
Correct: B
:::
"""


TWO_POINTERS_TECHNIQUE = _TwoPointersTechnique(
    key=DefinitionKey(
        name="two pointers technique",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["two-pointer technique"],
)
