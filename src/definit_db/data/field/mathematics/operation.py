from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.result import RESULT


class _Operation(Definition):
    forms = (
        "operate",
        "operates",
        "operations",
        "operating",
    )

    def _get_content(self) -> str:
        return f"""
A mathematical action performed on one or more {OBJECT.key.get_reference(phrase="objects")} to produce a
{RESULT.key.get_reference(phrase="result")}.

---

Addition is an operation: applied to the {OBJECT.key.get_reference(phrase="objects")} 2 and 3, it produces
the {RESULT.key.get_reference(phrase="result")} 5.

:::question
An action applied to 4 and 5 produces 20. Which option best classifies this action?
- A) An action performed on {OBJECT.key.get_reference(phrase="objects")} to produce a {RESULT.key.get_reference(phrase="result")}: an operation
- B) One of the {OBJECT.key.get_reference(phrase="objects")} it is applied to
- C) The {RESULT.key.get_reference(phrase="result")} it produces
- D) A group of {OBJECT.key.get_reference(phrase="objects")} considered together
Correct: A
:::
"""


OPERATION = _Operation(
    key=DefinitionKey(
        name="operation",
        field=FieldName.MATHEMATICS,
    )
)
