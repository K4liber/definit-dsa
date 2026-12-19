from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.algorithm import ALGORITHM
from definit_db.data.field.mathematics.definitions.fundamental.function import FUNCTION
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.problem.problem import PROBLEM


class _Complexity(Definition):
    def _get_content(self) -> str:
        return f"""
A measure of the resources required by an {ALGORITHM.key.get_reference()} to solve a {PROBLEM.key.get_reference()},
typically expressed as a {FUNCTION.key.get_reference()} of the {INPUT_DATA.key.get_reference(phrase="input")} size.
Complexity quantifies how the resource requirements grow as the {INPUT_DATA.key.get_reference(phrase="input")} size
increases, helping to evaluate and compare {ALGORITHM.key.get_reference()} efficiency.

---

An {ALGORITHM.key.get_reference()} that inspects every {NUMBER.key.get_reference(phrase="number")} in a sequence
performs one step per {NUMBER.key.get_reference(phrase="number")}: "3" {NUMBER.key.get_reference(phrase="numbers")}
require "3" steps and "6" {NUMBER.key.get_reference(phrase="numbers")} require "6" steps, so its complexity grows in
direct proportion to the {INPUT_DATA.key.get_reference(phrase="input")} size.
"""


COMPLEXITY = _Complexity(
    key=DefinitionKey(
        name="complexity",
        field=FieldName.MATHEMATICS,
    )
)
