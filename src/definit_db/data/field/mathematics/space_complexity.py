from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.complexity import COMPLEXITY
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.information import INFORMATION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.metric import METRIC
from definit_db.data.field.mathematics.probability import PROBABILITY
from definit_db.data.field.mathematics.randomness import RANDOMNESS
from definit_db.data.field.mathematics.sequence import SEQUENCE
from definit_db.data.field.mathematics.time_complexity import TIME_COMPLEXITY


class _SpaceComplexity(Definition):
    forms = ("memory usage",)

    plain_mentions = ("direct", "space")

    def _get_content(self) -> str:
        return f"""
A {METRIC.key.get_reference(phrase="measure")} of {COMPLEXITY.key.get_reference()} that quantifies the amount of
space an
{ALGORITHM.key.get_reference()} requires as a {FUNCTION.key.get_reference()} of the
{INPUT_DATA.key.get_reference(phrase="input")} size.
Next to {TIME_COMPLEXITY.key.get_reference("time complexity")}, space complexity is the second common
{METRIC.key.get_reference(phrase="measure")} of the
{EFFICIENCY.key.get_reference()} of an {ALGORITHM.key.get_reference(phrase="algorithm")}: it describes how the space
requirements grow with increasing {INPUT_DATA.key.get_reference(phrase="input")} size.

---

An {ALGORITHM.key.get_reference()} that copies every number of a
{SEQUENCE.key.get_reference()} into a new {SEQUENCE.key.get_reference(phrase="sequence")} {STORAGE.key.get_reference(phrase="stores")} one extra
number per {INPUT_DATA.key.get_reference(phrase="input")}: "3"
numbers require "3" {STORAGE.key.get_reference(phrase="stored")} numbers and "6"
numbers require "6", so its space complexity grows in direct proportion to the
{INPUT_DATA.key.get_reference(phrase="input")} size.

:::question
Next to {TIME_COMPLEXITY.key.get_reference(phrase="time complexity")}, which {METRIC.key.get_reference(phrase="measure")} of {COMPLEXITY.key.get_reference(phrase="complexity")} quantifies the space an {ALGORITHM.key.get_reference(phrase="algorithm")} requires as a {FUNCTION.key.get_reference(phrase="function")} of {INPUT_DATA.key.get_reference(phrase="input")} size?
- A) {PROBABILITY.key.get_reference(phrase="Probability")}
- B) {RANDOMNESS.key.get_reference(phrase="Randomness")}
- C) Space complexity
- D) {INFORMATION.key.get_reference(phrase="Information")}
Correct: C
:::
"""


SPACE_COMPLEXITY = _SpaceComplexity(
    key=DefinitionKey(
        name="space complexity",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["memory complexity"],
)
