from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.algorithm import ALGORITHM
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.asymptotic_runtime import ASYMPTOTIC_RUNTIME
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.optimization import OPTIMIZATION
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.performance import PERFORMANCE
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.time_complexity import TIME_COMPLEXITY
from definit_db.data.field.mathematics.definitions.fundamental.bound import BOUND
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.output import OUTPUT
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE
from definit_db.data.field.mathematics.definitions.problem.constraint import CONSTRAINT
from definit_db.data.field.mathematics.definitions.problem.problem import PROBLEM
from definit_db.data.field.mathematics.definitions.problem.solution import SOLUTION


class _BestConceivableRuntime(Definition):
    plain_mentions = ("based",)

    def _get_content(self) -> str:
        return f"""
best conceivable runtime (BCR) is the theoretical best {TIME_COMPLEXITY.key.get_reference("time complexity")} that any
{ALGORITHM.key.get_reference()} could possibly achieve for {SOLUTION.key.get_reference(phrase="solving")} a particular {PROBLEM.key.get_reference()}. It
represents a lower {BOUND.key.get_reference()} on the {ASYMPTOTIC_RUNTIME.key.get_reference(phrase="runtime")} based on the fundamental
{CONSTRAINT.key.get_reference("constraints")} of the {PROBLEM.key.get_reference(phrase="problem")}, such as the amount
of {INPUT_DATA.key.get_reference("input")} that must be examined or the {OUTPUT.key.get_reference(phrase="output")}
that must be produced. The BCR helps
identify whether an {ALGORITHM.key.get_reference(phrase="algorithm")} can be further {OPTIMIZATION.key.get_reference(phrase="optimized")} or if it has already
achieved the best possible
{PERFORMANCE.key.get_reference()}.

---

For the {PROBLEM.key.get_reference()} of finding the largest {NUMBER.key.get_reference()} in a
{SEQUENCE.key.get_reference()} of "n" {NUMBER.key.get_reference(phrase="numbers")}, every
{NUMBER.key.get_reference(phrase="number")} in the {INPUT_DATA.key.get_reference(phrase="input data")} must be inspected at least once,
otherwise the unexamined {NUMBER.key.get_reference(phrase="number")} could turn out to be the largest. The BCR for this
{PROBLEM.key.get_reference(phrase="problem")} is therefore "n" steps, and no
{ALGORITHM.key.get_reference(phrase="algorithm")} can {SOLUTION.key.get_reference(phrase="solve")} it correctly any faster.
"""


BEST_CONCEIVABLE_RUNTIME = _BestConceivableRuntime(
    DefinitionKey(name="best conceivable runtime", field=FieldName.MATHEMATICS),
    aliases=("BCR",),
)
