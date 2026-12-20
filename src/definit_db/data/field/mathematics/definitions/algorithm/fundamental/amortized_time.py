from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.algorithm import ALGORITHM
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.time_complexity import TIME_COMPLEXITY
from definit_db.data.field.mathematics.definitions.computation.computation import COMPUTATION
from definit_db.data.field.mathematics.definitions.fundamental.bound import BOUND
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.operation import OPERATION
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE


class _AmortizedTime(Definition):
    def _get_content(self) -> str:
        return f"""
A method of analyzing the {TIME_COMPLEXITY.key.get_reference("time complexity")} of a {SEQUENCE.key.get_reference()} of
{OPERATION.key.get_reference("operations")} by {COMPUTATION.key.get_reference(phrase="calculating")} the average cost per {OPERATION.key.get_reference()} over the
entire {SEQUENCE.key.get_reference(phrase="sequence")}, rather than analyzing individual
{OPERATION.key.get_reference(phrase="operations")} in isolation. This approach is particularly useful for
{ALGORITHM.key.get_reference("algorithms")} where some {OPERATION.key.get_reference(phrase="operations")} are expensive
but occur infrequently, while most {OPERATION.key.get_reference(phrase="operations")} are cheap. Amortized analysis
guarantees that the average cost per {OPERATION.key.get_reference(phrase="operation")} over any
{SEQUENCE.key.get_reference(phrase="sequence")} remains {BOUND.key.get_reference("bounded")}, even though individual
{OPERATION.key.get_reference(phrase="operations")} may occasionally be costly.

---

Over a {SEQUENCE.key.get_reference()} of "4" {OPERATION.key.get_reference("operations")} whose costs are the
{NUMBER.key.get_reference(phrase="numbers")} "1", "1", "1", and "5", the total cost "8" averages to an amortized cost of
"2" per {OPERATION.key.get_reference(phrase="operation")}, even though one
{OPERATION.key.get_reference(phrase="operation")} was much more expensive than the rest.
"""


AMORTIZED_TIME = _AmortizedTime(
    DefinitionKey(name="amortized time", field=FieldName.MATHEMATICS),
    aliases=("amortized complexity",),
)
