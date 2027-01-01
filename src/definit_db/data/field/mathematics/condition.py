from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.boolean_expression import BOOLEAN_EXPRESSION
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.result import RESULT


class _Condition(Definition):
    forms = (
        "conditions",
        "conditional",
        "unconditional",
    )

    def _get_content(self) -> str:
        return f"""
A {BOOLEAN_EXPRESSION.key.get_reference(phrase="boolean expression")} that is checked at a given moment and is either
true or false then. A condition is used to decide what happens next: an action is carried out, repeated, or stopped
depending on whether the condition is true.

---

"When the door is open" is a condition: if the door is open, the
{BOOLEAN_EXPRESSION.key.get_reference(phrase="boolean expression")} is true and the action goes ahead; if the door is
closed, it is false and the action does not go ahead. For a counter that stops at 5, the condition "count <= 5" is
true for 1, 2, 3, 4, and 5, and false from 6 on.

:::question
At count 6, `count <= 5` is false and an action is skipped. Which option best classifies `count <= 5`?
- A) A fixed {OBJECT.key.get_reference(phrase="object")} that never changes
- B) An {OPERATION.key.get_reference(phrase="operation")} on two numbers
- C) A {BOOLEAN_EXPRESSION.key.get_reference(phrase="boolean expression")} that is checked at a given moment and used to decide what happens next
- D) The {RESULT.key.get_reference(phrase="result")} of counting
Correct: C
:::
"""


CONDITION = _Condition(
    key=DefinitionKey(
        name="condition",
        field=FieldName.MATHEMATICS,
    ),
)
