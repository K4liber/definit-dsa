from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.array import ARRAY
from definit_db.data.field.computer_science.auxiliary_space import AUXILIARY_SPACE
from definit_db.data.field.computer_science.computing import COMPUTING
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.big_o_notation import BIG_O_NOTATION
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.index import INDEX
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.interval import INTERVAL
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.sorting import SORTING
from definit_db.data.field.mathematics.space_complexity import SPACE_COMPLEXITY
from definit_db.data.field.mathematics.time_complexity import TIME_COMPLEXITY
from definit_db.data.field.mathematics.time_vs_space_tradeoff import TIME_VS_SPACE_TRADE_OFF


class _Precomputation(Definition):
    plain_mentions = (
        "prefix",
        "P",
        "reduce",
        "reduces",
    )

    def _get_content(self) -> str:
        return f"""
A technique where some {RESULT.key.get_reference(phrase="results")} are
{COMPUTATION.key.get_reference(phrase="computed")} in advance and {STORAGE.key.get_reference(phrase="stored")}, 
so they can be reused later to reduce {COMPUTATION.key.get_reference(phrase="computation")} time.

Precomputation often improves {TIME_COMPLEXITY.key.get_reference("time complexity")} at the cost of higher
{SPACE_COMPLEXITY.key.get_reference("space complexity")}, illustrating a 
{TIME_VS_SPACE_TRADE_OFF.key.get_reference(phrase="time vs space trade-off")}.

---

Given the {SEQUENCE.key.get_reference()} [3, 1, 4, 1, 5], suppose we need to answer many queries
of the form "what is the sum of {ITEM.key.get_reference(phrase="elements")} from
{INDEX.key.get_reference(phrase="index")} i to {INDEX.key.get_reference(phrase="index")} j?"

Without precomputation: add up each {ITEM.key.get_reference(phrase="element")} between i and j on every query → {BIG_O_NOTATION.key.get_reference(phrase="O(n)")}
per query.

With precomputation — {STORAGE.key.get_reference(phrase="store")} prefix sums P where P[k] = sum of the first k {ITEM.key.get_reference(phrase="elements")}:

  P = [0, 3, 4, 8, 9, 14]

Any {INTERVAL.key.get_reference(phrase="range")} sum is then a single {OPERATION.key.get_reference()}: sum(i, j) =
P[j+1] - P[i] → {BIG_O_NOTATION.key.get_reference(phrase="O(1)")} per query.

For example, sum of {ITEM.key.get_reference(phrase="elements")} at {INDEX.key.get_reference(phrase="indices")} 1 to
3 = P[4] - P[1] = 9 - 3 = 6  ✓  (1 + 4 + 1 = 6)

The {COMPUTATION.key.get_reference(phrase="precomputed")} {ARRAY.key.get_reference(phrase="array")} costs {BIG_O_NOTATION.key.get_reference(phrase="O(n)")} {AUXILIARY_SPACE.key.get_reference(phrase="extra space")} but reduces each query's
{TIME_COMPLEXITY.key.get_reference("time complexity")} from {BIG_O_NOTATION.key.get_reference(phrase="O(n)")} to {BIG_O_NOTATION.key.get_reference(phrase="O(1)")}.

:::question
In this example, what is precomputation?
- A) {COMPUTING.key.get_reference(phrase="Computing")} {RESULT.key.get_reference(phrase="results")} twice
- B) {SORTING.key.get_reference(phrase="Sorting")} {INPUT_DATA.key.get_reference(phrase="input")}
- C) {STORAGE.key.get_reference(phrase="Storing")} {RESULT.key.get_reference(phrase="results")} without {COMPUTING.key.get_reference(phrase="computing")} them
- D) {COMPUTING.key.get_reference(phrase="Computing")} {RESULT.key.get_reference(phrase="results")} in advance and {STORAGE.key.get_reference(phrase="storing")} them for later reuse
Correct: D
:::
"""


PRECOMPUTATION = _Precomputation(
    key=DefinitionKey(
        name="precomputation",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["precalculation"],
)
