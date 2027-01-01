from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.operand import OPERAND
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.order import ORDER
from definit_db.data.field.mathematics.result import RESULT


class _CommutativeOperation(Definition):
    def _get_content(self) -> str:
        return f"""
An {OPERATION.key.get_reference(phrase="operation")} whose {RESULT.key.get_reference(phrase="result")} does not
depend on the
{ORDER.key.get_reference(phrase="order")} of its 
{OPERAND.key.get_reference(phrase="operands")}.

---

Addition is commutative: 2 + 3 and 3 + 2 both give the same {RESULT.key.get_reference(phrase="result")}, 5.

:::question
Is subtraction commutative?
- A) Yes, the {ORDER.key.get_reference(phrase="order")} gives the same {RESULT.key.get_reference(phrase="result")}
- B) No, the {ORDER.key.get_reference(phrase="order")} changes the {RESULT.key.get_reference(phrase="result")}
- C) Yes, because the {OPERAND.key.get_reference(phrase="operands")} are equal
- D) No, because it has one {OPERAND.key.get_reference(phrase="operand")}
Correct: B
:::
"""


COMMUTATIVE_OPERATION = _CommutativeOperation(
    key=DefinitionKey(
        name="commutative operation",
        field=FieldName.MATHEMATICS,
    )
)
