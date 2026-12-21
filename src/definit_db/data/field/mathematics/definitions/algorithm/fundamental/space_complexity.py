from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.fundamental.storage import STORAGE
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.algorithm import ALGORITHM
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.complexity import COMPLEXITY
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.time_complexity import TIME_COMPLEXITY
from definit_db.data.field.mathematics.definitions.fundamental.function import FUNCTION
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.metric import METRIC
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE


class _SpaceComplexity(Definition):
    forms = ("memory usage",)

    plain_mentions = ("direct",)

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

An {ALGORITHM.key.get_reference()} that copies every {NUMBER.key.get_reference(phrase="number")} of a
{SEQUENCE.key.get_reference()} into a new {SEQUENCE.key.get_reference(phrase="sequence")} {STORAGE.key.get_reference(phrase="stores")} one extra
{NUMBER.key.get_reference(phrase="number")} per {INPUT_DATA.key.get_reference(phrase="input")}: "3"
{NUMBER.key.get_reference(phrase="numbers")} require "3" {STORAGE.key.get_reference(phrase="stored")} {NUMBER.key.get_reference(phrase="numbers")} and "6"
{NUMBER.key.get_reference(phrase="numbers")} require "6", so its space complexity grows in direct proportion to the
{INPUT_DATA.key.get_reference(phrase="input")} size.
"""


SPACE_COMPLEXITY = _SpaceComplexity(
    key=DefinitionKey(
        name="space complexity",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["memory complexity"],
)
