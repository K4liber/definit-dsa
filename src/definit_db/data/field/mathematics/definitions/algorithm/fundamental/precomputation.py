from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.data_structure.collection.list.array import ARRAY
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.space_complexity import SPACE_COMPLEXITY
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.time_complexity import TIME_COMPLEXITY
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.time_vs_space_tradeoff import (
    TIME_VS_SPACE_TRADE_OFF,
)
from definit_db.data.field.mathematics.definitions.computation.computation import COMPUTATION
from definit_db.data.field.mathematics.definitions.fundamental.index import INDEX
from definit_db.data.field.mathematics.definitions.fundamental.interval import INTERVAL
from definit_db.data.field.mathematics.definitions.fundamental.item import ITEM
from definit_db.data.field.mathematics.definitions.fundamental.operation import OPERATION
from definit_db.data.field.mathematics.definitions.fundamental.result import RESULT
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE


class _Precomputation(Definition):
    def _get_content(self) -> str:
        return f"""
A technique where some {RESULT.key.get_reference(phrase="results")} are
{COMPUTATION.key.get_reference(phrase="computed")} in advance and stored, 
so they can be reused later to reduce {COMPUTATION.key.get_reference(phrase="computation")} time.

Precomputation often improves {TIME_COMPLEXITY.key.get_reference("time complexity")} at the cost of higher
{SPACE_COMPLEXITY.key.get_reference("space complexity")}, illustrating a 
{TIME_VS_SPACE_TRADE_OFF.key.get_reference()}.

---

Given the {SEQUENCE.key.get_reference()} [3, 1, 4, 1, 5], suppose we need to answer many queries
of the form "what is the sum of {ITEM.key.get_reference(phrase="elements")} from
{INDEX.key.get_reference(phrase="index")} i to {INDEX.key.get_reference(phrase="index")} j?"

Without precomputation: add up each {ITEM.key.get_reference(phrase="element")} between i and j on every query → O(n)
per query.

With precomputation — store prefix sums P where P[k] = sum of the first k {ITEM.key.get_reference(phrase="elements")}:

  P = [0, 3, 4, 8, 9, 14]

Any {INTERVAL.key.get_reference(phrase="range")} sum is then a single {OPERATION.key.get_reference()}: sum(i, j) =
P[j+1] - P[i] → O(1) per query.

For example, sum of {ITEM.key.get_reference(phrase="elements")} at {INDEX.key.get_reference(phrase="indices")} 1 to
3 = P[4] - P[1] = 9 - 3 = 6  ✓  (1 + 4 + 1 = 6)

The precomputed {ARRAY.key.get_reference(phrase="array")} costs O(n) extra
{SPACE_COMPLEXITY.key.get_reference("space")} but reduces each query's
{TIME_COMPLEXITY.key.get_reference("time complexity")} from O(n) to O(1).
"""


PRECOMPUTATION = _Precomputation(
    key=DefinitionKey(
        name="precomputation",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["precalculation"],
)
