from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.input_data import INPUT_DATA
from definit_db.data.field.mathematics.operand import OPERAND
from definit_db.data.field.mathematics.operation import OPERATION
from definit_db.data.field.mathematics.output import OUTPUT


class _UnaryOperation(Definition):
    def _get_content(self) -> str:
        return f"""
An {OPERATION.key.get_reference(phrase="operation")} that takes
exactly one {INPUT_DATA.key.get_reference(phrase="input")} (one {OPERAND.key.get_reference(phrase="operand")}).

---

Negating the number "7" to get "-7" is a unary operation:
it takes exactly one {INPUT_DATA.key.get_reference(phrase="input")}, "7", and produces one
{OUTPUT.key.get_reference(phrase="output")}, "-7".

:::question
In this example, what kind of {OPERATION.key.get_reference(phrase="operation")} is negating 7?
- A) An {OPERATION.key.get_reference(phrase="operation")} with no {INPUT_DATA.key.get_reference(phrase="inputs")}
- B) An {OPERATION.key.get_reference(phrase="operation")} with two {OPERAND.key.get_reference(phrase="operands")}
- C) A unary operation: it takes exactly one {OPERAND.key.get_reference(phrase="operand")}
- D) An {OPERATION.key.get_reference(phrase="operation")} that takes three {INPUT_DATA.key.get_reference(phrase="inputs")}
Correct: C
:::
"""


UNARY_OPERATION = _UnaryOperation(
    key=DefinitionKey(
        name="Unary operation",
        field=FieldName.MATHEMATICS,
    )
)
