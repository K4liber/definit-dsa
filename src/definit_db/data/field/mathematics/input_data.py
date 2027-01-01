from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.function import FUNCTION
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.output import OUTPUT
from definit_db.data.field.mathematics.result import RESULT


class _InputData(Definition):
    forms = ("inputs", "instance", "instances")

    plain_mentions = (
        "operates",
        "processes",
    )

    def _get_content(self) -> str:
        return f"""
The input data of a {FUNCTION.key.get_reference(phrase="function")} consists of the values
that the {FUNCTION.key.get_reference(phrase="function")} operates on to produce an
{OUTPUT.key.get_reference(phrase="output")}.

---

For the {FUNCTION.key.get_reference(phrase="function")} f(x) = x + 1, the number 3
is the input data; the {FUNCTION.key.get_reference(phrase="function")} processes it to produce the
{OUTPUT.key.get_reference(phrase="output")} 4.

:::question
For `f(x) = x + 1`, using input 8 returns 9. Which value is the input data?
- A) `8`
- B) `9`
- C) `x + 1`
- D) `1`
Correct: A
:::
"""


INPUT_DATA = _InputData(DefinitionKey(name="input data", field=FieldName.MATHEMATICS), aliases=["input"])
