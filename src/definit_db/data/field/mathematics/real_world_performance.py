from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.asymptotic_behavior import ASYMPTOTIC_BEHAVIOR
from definit_db.data.field.mathematics.asymptotic_runtime import ASYMPTOTIC_RUNTIME
from definit_db.data.field.mathematics.big_o_notation import BIG_O_NOTATION
from definit_db.data.field.mathematics.bound import BOUND
from definit_db.data.field.mathematics.complexity import COMPLEXITY
from definit_db.data.field.mathematics.constant_factor import CONSTANT_FACTOR
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.metric import METRIC
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.performance import PERFORMANCE
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.solution import SOLUTION
from definit_db.data.field.mathematics.space_complexity import SPACE_COMPLEXITY
from definit_db.data.field.mathematics.time_complexity import TIME_COMPLEXITY


class _RealWorldPerformance(Definition):
    plain_mentions = (
        "applications",
        "factors",
        "refers",
        "scales",
    )

    def _get_content(self) -> str:
        return f"""
The real-world {PERFORMANCE.key.get_reference()} of an {ALGORITHM.key.get_reference()} refers to its actual execution
{EFFICIENCY.key.get_reference()} in practical applications, as opposed to theoretical {COMPLEXITY.key.get_reference()}
analysis. While {TIME_COMPLEXITY.key.get_reference("time complexity")} and
{SPACE_COMPLEXITY.key.get_reference("space complexity")} provide {ASYMPTOTIC_BEHAVIOR.key.get_reference("asymptotic")}
{BOUND.key.get_reference("bounds")} that describe how an {ALGORITHM.key.get_reference(phrase="algorithm")} scales,
real-world performance considers the actual {ASYMPTOTIC_RUNTIME.key.get_reference(phrase="runtime")} behavior with typical {INPUT_DATA.key.get_reference("input data")}
and implementation-specific factors. An {ALGORITHM.key.get_reference(phrase="algorithm")} with better theoretical
{COMPLEXITY.key.get_reference(phrase="complexity")} may perform worse in practice, and vice versa.

---

Consider two {ALGORITHM.key.get_reference(phrase="algorithms")} {SOLUTION.key.get_reference(phrase="solving")} the same {PROBLEM.key.get_reference()}:


{ALGORITHM.key.get_reference(phrase="Algorithm")} A: 100·n   {OPERATION.key.get_reference(phrase="operations")}  —
{BIG_O_NOTATION.key.get_reference(phrase="O(n)")},  but a large {CONSTANT_FACTOR.key.get_reference(phrase="constant factor")} of 100

{ALGORITHM.key.get_reference(phrase="Algorithm")} B:    n²   {OPERATION.key.get_reference(phrase="operations")}  —
O(n²), {CONSTANT_FACTOR.key.get_reference(phrase="constant factor")} of 1


Theoretical {COMPLEXITY.key.get_reference()} says A is {ASYMPTOTIC_BEHAVIOR.key.get_reference(phrase="asymptotically")} better. Yet for small
{INPUT_DATA.key.get_reference("inputs")} A is actually slower:


n =  5: A = 500 ops, B = 25 ops → B wins

n = 50: A = 5 000 ops, B = 2 500 ops → B wins

n = 100: A = 10 000 ops, B = 10 000 ops → tie

n = 200: A = 20 000 ops, B = 40 000 ops → A wins

For real-world workloads where n is usually small, the {ALGORITHM.key.get_reference()} with the
worse theoretical {COMPLEXITY.key.get_reference()} can be the better practical choice.

:::question
For small {INPUT_DATA.key.get_reference(phrase="inputs")}, an `O(n²)` {ALGORITHM.key.get_reference(phrase="algorithm")} runs faster than an `O(n)` {ALGORITHM.key.get_reference(phrase="algorithm")} because of {CONSTANT_FACTOR.key.get_reference(phrase="constant factors")}. Which option best classifies this consideration?
- A) It ignores actual {ASYMPTOTIC_RUNTIME.key.get_reference(phrase="runtime")} behavior
- B) They are identical
- C) It only {METRIC.key.get_reference(phrase="measures")} memory
- D) It considers actual {ASYMPTOTIC_RUNTIME.key.get_reference(phrase="runtime")} behavior with typical {INPUT_DATA.key.get_reference(phrase="input data")} and implementation-specific factors, not just {ASYMPTOTIC_BEHAVIOR.key.get_reference(phrase="asymptotic")} {BOUND.key.get_reference(phrase="bounds")}
Correct: D
:::
"""


REAL_WORLD_PERFORMANCE = _RealWorldPerformance(
    DefinitionKey(name="real-world performance", field=FieldName.MATHEMATICS)
)
