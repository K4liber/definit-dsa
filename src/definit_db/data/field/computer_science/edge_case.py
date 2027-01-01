from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.computer_science.software_system import SOFTWARE_SYSTEM
from definit_db.data.field.computer_science.test_case import TEST_CASE
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.boundary import BOUNDARY
from definit_db.data.field.mathematics.condition import CONDITION
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.item import ITEM
from definit_db.data.field.mathematics.randomness import RANDOMNESS
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.sorting import SORTING
from definit_db.data.field.mathematics.uniqueness import UNIQUENESS


class _EdgeCase(Definition):
    forms = ("edge cases",)

    def _get_content(self) -> str:
        return f"""
A {TEST_CASE.key.get_reference("test case")} designed to cover unusual or
{BOUNDARY.key.get_reference(phrase="boundary")} {CONDITION.key.get_reference(phrase="conditions")} where a 
{SOFTWARE_SYSTEM.key.get_reference("system")}, {ALGORITHM.key.get_reference("algorithm")}, or 
{FUNCTION.key.get_reference("function")} may behave differently.

---

For a {FUNCTION.key.get_reference(phrase="function")} that finds the smallest {ITEM.key.get_reference()} in a
{LIST.key.get_reference()}, the edge cases include the empty {LIST.key.get_reference(phrase="list")} (no
{ITEM.key.get_reference()} to choose), a single-{ITEM.key.get_reference(phrase="element")}
{LIST.key.get_reference(phrase="list")} (only one candidate), and a {LIST.key.get_reference(phrase="list")} where every
{ITEM.key.get_reference()} is equal (no {UNIQUENESS.key.get_reference(phrase="unique")} smallest). Each sits at a
{BOUNDARY.key.get_reference(phrase="boundary")} the {FUNCTION.key.get_reference(phrase="function")} must handle without
crashing or returning a wrong {RESULT.key.get_reference(phrase="result")}.

:::question
In this example, which {INPUT_DATA.key.get_reference(phrase="input")} is an edge case?
- A) A {LIST.key.get_reference(phrase="list")} of 100 {SORTING.key.get_reference(phrase="sorted")} numbers
- B) A {LIST.key.get_reference(phrase="list")} of {RANDOMNESS.key.get_reference(phrase="random")} numbers
- C) A {LIST.key.get_reference(phrase="list")} of 10 numbers
- D) The empty {LIST.key.get_reference(phrase="list")}
Correct: D
:::
"""


EDGE_CASE = _EdgeCase(
    key=DefinitionKey(
        name="edge case",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("corner case", "boundary case"),
)
