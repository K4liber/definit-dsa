from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.expression import EXPRESSION
from definit_db.data.field.mathematics.object import OBJECT
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.result import RESULT


class _Operand(Definition):
    forms = ("operands",)

    def _get_content(self) -> str:
        return f"""
An {OBJECT.key.get_reference()} that an {OPERATION.key.get_reference()} is applied to.

---

In the {EXPRESSION.key.get_reference()} 2 + 3, the {OBJECT.key.get_reference(phrase="objects")} 2 and 3 are the 
operands of the addition.

:::question
In this example, what are 2 and 3?
- A) The {RESULT.key.get_reference(phrase="results")} of the addition
- B) The operands: the {OBJECT.key.get_reference(phrase="objects")} that the {OPERATION.key.get_reference(phrase="operation")} is applied to
- C) The {EXPRESSION.key.get_reference(phrase="expression")} containing the {OPERATION.key.get_reference(phrase="operation")}
- D) The values the addition produces
Correct: B
:::
"""


OPERAND = _Operand(
    key=DefinitionKey(
        name="operand",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["argument"],
)
