from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.bound import BOUND
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.time_complexity import TIME_COMPLEXITY


class _AmortizedTime(Definition):
    def _get_content(self) -> str:
        return f"""
A method of analyzing the {TIME_COMPLEXITY.key.get_reference("time complexity")} of a {SEQUENCE.key.get_reference()} of
{OPERATION.key.get_reference("operations")} by {COMPUTATION.key.get_reference(phrase="calculating")} the average cost per {OPERATION.key.get_reference()} over the
entire {SEQUENCE.key.get_reference(phrase="sequence")}, rather than analyzing individual
{OPERATION.key.get_reference(phrase="operations")} in isolation. This approach is particularly useful for
{ALGORITHM.key.get_reference("algorithms")} where some {OPERATION.key.get_reference(phrase="operations")} are expensive
but occur infrequently, while most {OPERATION.key.get_reference(phrase="operations")} are cheap. Amortized analysis
gives a {BOUND.key.get_reference(phrase="bound")} on the average cost per {OPERATION.key.get_reference(phrase="operation")} over the
{SEQUENCE.key.get_reference(phrase="sequence")} being analyzed, even though individual
{OPERATION.key.get_reference(phrase="operations")} may occasionally be costly.

---

Over a {SEQUENCE.key.get_reference()} of "4" {OPERATION.key.get_reference("operations")} whose costs are the
numbers "1", "1", "1", and "5", the total cost "8" averages to an amortized cost of
"2" per {OPERATION.key.get_reference(phrase="operation")}, even though one
{OPERATION.key.get_reference(phrase="operation")} was much more expensive than the rest.

:::question
A {SEQUENCE.key.get_reference(phrase="sequence")} of 4 {OPERATION.key.get_reference(phrase="operations")} has costs 2, 2, 2, and 6. What is the average cost for each one?
- A) 2
- B) 3
- C) 6
- D) 12
Correct: B
:::
"""


AMORTIZED_TIME = _AmortizedTime(
    DefinitionKey(name="amortized time", field=FieldName.MATHEMATICS),
    aliases=("amortized complexity",),
)
