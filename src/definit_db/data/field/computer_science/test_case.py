from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.set import SET
from definit_db.data.field.computer_science.test import TEST
from definit_db.data.field.mathematics.criterion import CRITERION
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.output import OUTPUT
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.set import SET as MATHEMATICS_SET
from definit_db.data.field.mathematics.sorting import SORTING


class _TestCase(Definition):
    forms = ("test cases",)

    plain_mentions = (
        "evaluation",
        "instance",
    )

    def _get_content(self) -> str:
        return f"""
A single instance of a {TEST.key.get_reference("test")}, defined by a specific
{SET.key.get_reference("set")} of {INPUT_DATA.key.get_reference("inputs")}, evaluation 
{CRITERION.key.get_reference("criteria")} and expected {RESULT.key.get_reference(phrase="results")}.

---

One test case for a {FUNCTION.key.get_reference()} that performs {SORTING.key.get_reference()} is:
{INPUT_DATA.key.get_reference(phrase="input")} [3, 1, 2], expected {OUTPUT.key.get_reference(phrase="output")} [1,
2, 3]. Another test case for the same
{FUNCTION.key.get_reference(phrase="function")} is: {INPUT_DATA.key.get_reference(phrase="input")} [5, 5, 5] (a
{LIST.key.get_reference("list")} where every number is the same), expected
{OUTPUT.key.get_reference(phrase="output")} [5, 5, 5]. Each
test case checks the {FUNCTION.key.get_reference(phrase="function")} against one specific situation; together, many test
cases build confidence that the {FUNCTION.key.get_reference(phrase="function")} works in general.

:::question
A single check uses the {INPUT_DATA.key.get_reference(phrase="input")} `[3, 1, 2]` and expects `[1, 2, 3]`. Which option best classifies this check?
- A) Many {TEST.key.get_reference(phrase="tests")} together
- B) A specific {MATHEMATICS_SET.key.get_reference(phrase="set")} of {INPUT_DATA.key.get_reference(phrase="inputs")}, evaluation {CRITERION.key.get_reference(phrase="criteria")}, and expected {RESULT.key.get_reference(phrase="results")}
- C) A {TEST.key.get_reference(phrase="test")} {RESULT.key.get_reference(phrase="result")}
- D) A {PROGRAM.key.get_reference(phrase="program")}
Correct: B
:::
"""


TEST_CASE = _TestCase(
    key=DefinitionKey(
        name="test case",
        field=FieldName.COMPUTER_SCIENCE,
    )
)
