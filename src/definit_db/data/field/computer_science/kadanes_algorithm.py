from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.subarray import SUBARRAY
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.big_o_notation import BIG_O_NOTATION
from definit_db.data.field.mathematics.dynamic_programming import DYNAMIC_PROGRAMMING
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.linear_time_complexity import LINEAR_TIME_COMPLEXITY
from definit_db.data.field.mathematics.optimization import OPTIMIZATION
from definit_db.data.field.mathematics.path import PATH
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.recurrence import RECURRENCE
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.solution import SOLUTION


class _KadanesAlgorithm(Definition):
    plain_mentions = ("tracing",)

    def _get_content(self) -> str:
        return f"""
Kadane's algorithm is an {ALGORITHM.key.get_reference(phrase="algorithm")} for finding a contiguous
{SUBARRAY.key.get_reference(phrase="subarray")} with maximum sum in a numeric
{SEQUENCE.key.get_reference(phrase="sequence")}. It uses a
{DYNAMIC_PROGRAMMING.key.get_reference(phrase="dynamic programming")}
{RECURRENCE.key.get_reference(phrase="recurrence")} that tracks the best {SUBARRAY.key.get_reference(phrase="subarray")}
ending at the current position and the best {SUBARRAY.key.get_reference(phrase="subarray")} seen so far, producing an
{OPTIMIZATION.key.get_reference(phrase="optimized")} {LINEAR_TIME_COMPLEXITY.key.get_reference(phrase="linear-time")}
({BIG_O_NOTATION.key.get_reference(phrase="O(n)")}) {SOLUTION.key.get_reference(phrase="solution")} to the maximum
{SUBARRAY.key.get_reference(phrase="subarray")} {PROBLEM.key.get_reference(phrase="problem")}.

---

For the {SEQUENCE.key.get_reference(phrase="sequence")} [-2, 1, -3, 4, -1, 2, 1, -5, 4], Kadane's algorithm walks left
to right, at each step choosing between extending the current {SUBARRAY.key.get_reference(phrase="subarray")} or
starting fresh. At each position it keeps the best sum ending there
(`current = max(sum([subarray ending here]), element)`) and the best sum seen so far
(`best = max(best, current)`):


-2: current = max(sum([-2]), 0 + -2) = -2, best = sum([-2]) = -2 (initialize)


1: current = max(sum([1]), -2 + 1) = 1, best = max(sum([-2]), sum([1])) = 1 (start fresh)


-3: current = max(sum([-3]), 1 + -3) = -2, best = max(sum([1]), sum([-3])) = 1 (extend; best unchanged)


4: current = max(sum([4]), -2 + 4) = 4, best = max(sum([1]), sum([4])) = 4 (start fresh)


-1: current = max(sum([4, -1]), 4 + -1) = 3, best = max(sum([4]), sum([4, -1])) = 4 (extend; best unchanged)


2: current = max(sum([4, -1, 2]), 3 + 2) = 5, best = max(sum([4]), sum([4, -1, 2])) = 5 (extend)


1: current = max(sum([4, -1, 2, 1]), 5 + 1) = 6, best = max(sum([4, -1, 2]), sum([4, -1, 2, 1])) = 6 (extend)


-5: current = max(sum([4, -1, 2, 1, -5]), 6 + -5) = 1, best = max(sum([4, -1, 2, 1]), sum([4, -1, 2, 1, -5])) = 6 
(extend; best unchanged)


4: current = max(sum([4, -1, 2, 1, -5, 4]), 1 + 4) = 5, best = max(sum([4, -1, 2, 1]), sum([4, -1, 2, 1, -5, 4])) = 6 
(extend; best unchanged)


The best {SUBARRAY.key.get_reference(phrase="subarray")} ends where `best` reached 6, at the
{ITEM.key.get_reference(phrase="element")} `1`, tracing back
to `[4, -1, 2, 1]` — whose sum is 6, larger than any other contiguous {SUBARRAY.key.get_reference(phrase="subarray")} in
the {SEQUENCE.key.get_reference(phrase="sequence")}.

:::question
What {PROBLEM.key.get_reference(phrase="problem")} does Kadane's algorithm {SOLUTION.key.get_reference(phrase="solve")}?
- A) Summing a {SEQUENCE.key.get_reference(phrase="sequence")}
- B) Finding a contiguous {SUBARRAY.key.get_reference(phrase="subarray")} with maximum sum in {LINEAR_TIME_COMPLEXITY.key.get_reference(phrase="linear time")}
- C) Finding the shortest {PATH.key.get_reference(phrase="path")}
- D) Searching a text
Correct: B
:::
"""


KADANES_ALGORITHM = _KadanesAlgorithm(
    key=DefinitionKey(
        name="Kadane's algorithm",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["maximum subarray algorithm"],
)
