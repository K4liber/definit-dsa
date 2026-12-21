from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.algorithm import ALGORITHM
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.resources import RESOURCES
from definit_db.data.field.mathematics.definitions.fundamental.function import FUNCTION
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.metric import METRIC
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE
from definit_db.data.field.mathematics.definitions.problem.problem import PROBLEM
from definit_db.data.field.mathematics.definitions.problem.solution import SOLUTION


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

An {ALGORITHM.key.get_reference()} that inspects every {NUMBER.key.get_reference(phrase="number")} in a
{SEQUENCE.key.get_reference()} performs one step per {NUMBER.key.get_reference(phrase="number")}: "3"
{NUMBER.key.get_reference(phrase="numbers")} require "3" steps and "6" {NUMBER.key.get_reference(phrase="numbers")}
require "6" steps, so its complexity grows in direct proportion to the {INPUT_DATA.key.get_reference(phrase="input")}
size.
"""


COMPLEXITY = _Complexity(
    key=DefinitionKey(
        name="complexity",
        field=FieldName.MATHEMATICS,
    )
)
