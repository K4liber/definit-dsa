from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.mathematics.condition import CONDITION
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.output import OUTPUT
from definit_db.data.field.mathematics.result import RESULT
from definit_db.data.field.mathematics.sorting import SORTING


class _Test(Definition):
    forms = (
        "testing",
        "tests",
        "tested",
    )

    plain_mentions = ("passes",)

    def _get_content(self) -> str:
        return f"""
A procedure or experiment used to evaluate whether a system or component
behaves as expected under specified {CONDITION.key.get_reference(phrase="conditions")}.

A test typically takes some {DATA.key.get_reference("data")} (the {INPUT_DATA.key.get_reference(phrase="input data")}) and produces
observations ({OUTPUT.key.get_reference(phrase="outputs")}) that can be compared to expected
{RESULT.key.get_reference(phrase="results")}.

---

To test a {FUNCTION.key.get_reference()} that performs {SORTING.key.get_reference()} on
numbers, one might give it the
{INPUT_DATA.key.get_reference(phrase="input")} [3, 1, 2] and check whether it returns [1, 2, 3]. The test passes when
the actual {OUTPUT.key.get_reference(phrase="output")} matches the expected
{OUTPUT.key.get_reference(phrase="output")}, and fails when it does not — revealing either a mistake in the
{FUNCTION.key.get_reference(phrase="function")} or a mistake in the expected
{RESULT.key.get_reference(phrase="result")}.

:::question
A {SORTING.key.get_reference(phrase="sorting")} {FUNCTION.key.get_reference(phrase="function")} receives {INPUT_DATA.key.get_reference(phrase="input")} [3, 1, 2]. The expected {OUTPUT.key.get_reference(phrase="output")} is [1, 2, 3], but the actual {OUTPUT.key.get_reference(phrase="output")} is [1, 3, 2]. Is the test successful?
- A) Yes, the actual {OUTPUT.key.get_reference(phrase="output")} matches
- B) No, the actual {OUTPUT.key.get_reference(phrase="output")} differs
- C) Yes, the {INPUT_DATA.key.get_reference(phrase="input")} is {SORTING.key.get_reference(phrase="sorted")}
- D) No, the {INPUT_DATA.key.get_reference(phrase="input")} is empty
Correct: B
:::
"""


TEST = _Test(
    key=DefinitionKey(
        name="test",
        field=FieldName.COMPUTER_SCIENCE,
    )
)
