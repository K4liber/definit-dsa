from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.asymptotic_runtime import ASYMPTOTIC_RUNTIME
from definit_db.data.field.mathematics.bound import BOUND
from definit_db.data.field.mathematics.constraint import CONSTRAINT
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.optimization import OPTIMIZATION
from definit_db.data.field.mathematics.output import OUTPUT
from definit_db.data.field.mathematics.performance import PERFORMANCE
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.solution import SOLUTION
from definit_db.data.field.mathematics.time_complexity import TIME_COMPLEXITY
from definit_db.data.field.mathematics.worst_case import WORST_CASE


class _BestConceivableRuntime(Definition):
    plain_mentions = ("based",)

    def _get_content(self) -> str:
        return f"""
The best conceivable runtime is the theoretical best {TIME_COMPLEXITY.key.get_reference("time complexity")} that any
{ALGORITHM.key.get_reference()} could possibly achieve for {SOLUTION.key.get_reference(phrase="solving")} a particular {PROBLEM.key.get_reference()}. It
represents a lower {BOUND.key.get_reference()} on the {ASYMPTOTIC_RUNTIME.key.get_reference(phrase="runtime")} based on the fundamental
{CONSTRAINT.key.get_reference("constraints")} of the {PROBLEM.key.get_reference(phrase="problem")}, such as the amount
of {INPUT_DATA.key.get_reference("input")} that must be examined or the {OUTPUT.key.get_reference(phrase="output")}
that must be produced. The BCR helps
identify whether an {ALGORITHM.key.get_reference(phrase="algorithm")} can be further {OPTIMIZATION.key.get_reference(phrase="optimized")} or if it has already
achieved the best possible
{PERFORMANCE.key.get_reference()}.

---

For the {PROBLEM.key.get_reference()} of finding the largest number in a
{SEQUENCE.key.get_reference()} of "n" numbers, every
number in the {INPUT_DATA.key.get_reference(phrase="input data")} must be inspected at least once,
otherwise the unexamined number could turn out to be the largest. The BCR for this
{PROBLEM.key.get_reference(phrase="problem")} is therefore "n" steps, and no
{ALGORITHM.key.get_reference(phrase="algorithm")} can {SOLUTION.key.get_reference(phrase="solve")} it correctly any faster.

:::question
What is the best conceivable runtime (BCR) for a {PROBLEM.key.get_reference(phrase="problem")}?
- A) The {ASYMPTOTIC_RUNTIME.key.get_reference(phrase="runtime")} of the fastest existing {ALGORITHM.key.get_reference(phrase="algorithm")}
- B) The theoretical best {TIME_COMPLEXITY.key.get_reference(phrase="time complexity")} any {ALGORITHM.key.get_reference(phrase="algorithm")} could achieve: a lower {BOUND.key.get_reference(phrase="bound")} based on the fundamental {CONSTRAINT.key.get_reference(phrase="constraints")} of the {PROBLEM.key.get_reference(phrase="problem")}
- C) The {WORST_CASE.key.get_reference(phrase="worst-case")} {ASYMPTOTIC_RUNTIME.key.get_reference(phrase="runtime")}
- D) The average {ASYMPTOTIC_RUNTIME.key.get_reference(phrase="runtime")}
Correct: B
:::
"""


BEST_CONCEIVABLE_RUNTIME = _BestConceivableRuntime(
    DefinitionKey(name="best conceivable runtime", field=FieldName.MATHEMATICS),
    aliases=("BCR",),
)
