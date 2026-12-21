from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.function import FUNCTION
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.output import OUTPUT


class _InputData(Definition):
    forms = ("inputs", "instance", "instances")

    plain_mentions = (
        "operates",
        "processed",
        "processes",
    )

    def _get_content(self) -> str:
        return f"""
The input data of a {FUNCTION.key.get_reference()} is what the {FUNCTION.key.get_reference(phrase="function")}
receives to be processed. It represents the
initial state or values that the {FUNCTION.key.get_reference(phrase="function")} operates on to produce an
{OUTPUT.key.get_reference(phrase="output")}.

---

For the {FUNCTION.key.get_reference(phrase="function")} f(x) = x + 1, the {NUMBER.key.get_reference(phrase="number")} 3
is the input data; the {FUNCTION.key.get_reference(phrase="function")} processes it to produce the
{OUTPUT.key.get_reference(phrase="output")} 4.
"""


INPUT_DATA = _InputData(DefinitionKey(name="input data", field=FieldName.MATHEMATICS), aliases=["input"])
