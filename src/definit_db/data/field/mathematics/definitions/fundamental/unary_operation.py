from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.operand import OPERAND
from definit_db.data.field.mathematics.definitions.fundamental.operation import OPERATION
from definit_db.data.field.mathematics.definitions.fundamental.output import OUTPUT


class _UnaryOperation(Definition):
    def _get_content(self) -> str:
        return f"""
An {OPERATION.key.get_reference(phrase="operation")} that takes
exactly one {INPUT_DATA.key.get_reference(phrase="input")} (one {OPERAND.key.get_reference(phrase="operand")}).

---

Negating the {NUMBER.key.get_reference("number")} "7" to get "-7" is a unary operation: 
it takes exactly one {INPUT_DATA.key.get_reference(phrase="input")}, "7", and produces one
{OUTPUT.key.get_reference(phrase="output")}, "-7".
"""


UNARY_OPERATION = _UnaryOperation(
    key=DefinitionKey(
        name="Unary operation",
        field=FieldName.MATHEMATICS,
    )
)
