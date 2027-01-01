from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data_type import DATA_TYPE
from definit_db.data.field.computer_science.object import OBJECT


class _Operation(Definition):
    forms = (
        "operate",
        "operates",
        "operations",
        "operating",
    )

    def _get_content(self) -> str:
        return f"""
An action that is carried out to accomplish a given task. In the most simple scenario, 
it is an action performed on at least one {OBJECT.key.get_reference(phrase="object")}.

---

Appending a new score to the {OBJECT.key.get_reference(phrase="object")} (72, 85, 90), producing (72, 85, 90, 91), is an
operation: it is an action carried out on that {OBJECT.key.get_reference(phrase="object")} to accomplish the task of
adding a value.

:::question
In this example, what is appending a new score an example of?
- A) A {DATA_TYPE.key.get_reference(phrase="data type")}
- B) An {OBJECT.key.get_reference(phrase="object")} itself
- C) An operation: an action carried out on an {OBJECT.key.get_reference(phrase="object")} to accomplish a task
- D) A value inside an {OBJECT.key.get_reference(phrase="object")}
Correct: C
:::
"""


OPERATION = _Operation(
    key=DefinitionKey(
        name="operation",
        field=FieldName.COMPUTER_SCIENCE,
    )
)
