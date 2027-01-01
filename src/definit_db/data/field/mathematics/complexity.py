from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.information import INFORMATION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.metric import METRIC
from definit_db.data.field.mathematics.probability import PROBABILITY
from definit_db.data.field.mathematics.problem import PROBLEM
from definit_db.data.field.mathematics.randomness import RANDOMNESS
from definit_db.data.field.mathematics.resources import RESOURCES
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.solution import SOLUTION


class _Complexity(Definition):
    forms = ("hardness",)

    plain_mentions = ("direct",)

    def _get_content(self) -> str:
        return f"""
A {METRIC.key.get_reference(phrase="measure")} of the {RESOURCES.key.get_reference(phrase="resources")} required by
an {ALGORITHM.key.get_reference()} to
{SOLUTION.key.get_reference(phrase="solve")} a {PROBLEM.key.get_reference()}, typically expressed as a {FUNCTION.key.get_reference()} of the
{INPUT_DATA.key.get_reference(phrase="input")} size.
Complexity quantifies how the {RESOURCES.key.get_reference(phrase="resource")} requirements grow as the
{INPUT_DATA.key.get_reference(phrase="input")} size increases, helping to evaluate and compare
{ALGORITHM.key.get_reference()} {EFFICIENCY.key.get_reference()}.

---

An {ALGORITHM.key.get_reference()} that inspects every number in a
{SEQUENCE.key.get_reference()} performs one step per number: "3"
numbers require "3" steps and "6" numbers
require "6" steps, so its complexity grows in direct proportion to the {INPUT_DATA.key.get_reference(phrase="input")}
size.

:::question
In this example, which {METRIC.key.get_reference(phrase="measure")} quantifies how the required {RESOURCES.key.get_reference(phrase="resources")} grow with {INPUT_DATA.key.get_reference(phrase="input")} size?
- A) {PROBABILITY.key.get_reference(phrase="Probability")}
- B) {RANDOMNESS.key.get_reference(phrase="Randomness")}
- C) {INFORMATION.key.get_reference(phrase="Information")}
- D) Complexity
Correct: D
:::
"""


COMPLEXITY = _Complexity(
    key=DefinitionKey(
        name="complexity",
        field=FieldName.MATHEMATICS,
    )
)
