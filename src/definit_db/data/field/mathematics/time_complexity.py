from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.complexity import COMPLEXITY
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.metric import METRIC
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.probability import PROBABILITY
from definit_db.data.field.mathematics.randomness import RANDOMNESS
from definit_db.data.field.mathematics.sequence import SEQUENCE


class _TimeComplexity(Definition):

    plain_mentions = ("direct",)

    def _get_content(self) -> str:
        return f"""
A {METRIC.key.get_reference(phrase="measure")} of {COMPLEXITY.key.get_reference()} that quantifies the amount of
time an {ALGORITHM.key.get_reference()}
takes to complete as a {FUNCTION.key.get_reference()} of the {INPUT_DATA.key.get_reference(phrase="input")} size.
Time complexity is the most common {METRIC.key.get_reference(phrase="measure")} of the
{EFFICIENCY.key.get_reference()} of an
{ALGORITHM.key.get_reference(phrase="algorithm")}: it describes how the number of
{OPERATION.key.get_reference(phrase="operations")} or execution time grows with increasing
{INPUT_DATA.key.get_reference(phrase="input")} size.

---

An {ALGORITHM.key.get_reference()} that adds up every number in a
{SEQUENCE.key.get_reference()} performs one addition per number, so summing "4"
numbers takes "4" {OPERATION.key.get_reference(phrase="operations")} and "8"
numbers takes "8"; its time complexity grows in direct proportion to the
{INPUT_DATA.key.get_reference(phrase="input")} size.

:::question
In this example, which {METRIC.key.get_reference(phrase="measure")} of {COMPLEXITY.key.get_reference(phrase="complexity")} does summing the numbers describe?
- A) The number of {OPERATION.key.get_reference(phrase="operations")}
- B) Time complexity
- C) {PROBABILITY.key.get_reference(phrase="Probability")}
- D) {RANDOMNESS.key.get_reference(phrase="Randomness")}
Correct: B
:::
"""


TIME_COMPLEXITY = _TimeComplexity(
    key=DefinitionKey(
        name="time_complexity",
        field=FieldName.MATHEMATICS,
    )
)
