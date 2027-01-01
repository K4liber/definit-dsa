from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.big_o_notation import BIG_O_NOTATION
from definit_db.data.field.mathematics.collection import COLLECTION
from definit_db.data.field.mathematics.complexity import COMPLEXITY
from definit_db.data.field.mathematics.constraint import CONSTRAINT
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.performance import PERFORMANCE
from definit_db.data.field.mathematics.resources import RESOURCES
from definit_db.data.field.mathematics.sorting import SORTING


class _Bottleneck(Definition):
    forms = ("bottlenecks",)

    plain_mentions = (
        "limits",
        "process",
    )

    def _get_content(self) -> str:
        return f"""
A step or {RESOURCES.key.get_reference(phrase="resource")} that limits overall
{PERFORMANCE.key.get_reference(phrase="performance")} because it is the
most {CONSTRAINT.key.get_reference("constrained")} part of a process.

In {ALGORITHM.key.get_reference("algorithm")} analysis, a bottleneck is often the
{OPERATION.key.get_reference("operation")} that dominates the {COMPLEXITY.key.get_reference("complexity")}.

---

An {ALGORITHM.key.get_reference(phrase="algorithm")} first applies {SORTING.key.get_reference()} to a
{COLLECTION.key.get_reference()} of n
{ITEM.key.get_reference("elements")} in
{BIG_O_NOTATION.key.get_reference(phrase="O(n log n)")} time, then scans it once in
{BIG_O_NOTATION.key.get_reference(phrase="O(n)")} time. The {SORTING.key.get_reference("sorting")} step is the
bottleneck, since its {COMPLEXITY.key.get_reference("complexity")} grows faster than the scanning step as n
increases, so it dominates the {ALGORITHM.key.get_reference(phrase="algorithm")}'s overall running time.

:::question
An {ALGORITHM.key.get_reference(phrase="algorithm")} has three steps with {COMPLEXITY.key.get_reference(phrase="complexity")} `O(n)`, `O(n²)`, and `O(log n)`. Which step is the bottleneck?
- A) `O(n)`
- B) `O(n²)`
- C) `O(log n)`
- D) All three equally
Correct: B
:::
"""


BOTTLENECK = _Bottleneck(
    key=DefinitionKey(
        name="bottleneck",
        field=FieldName.MATHEMATICS,
    )
)
