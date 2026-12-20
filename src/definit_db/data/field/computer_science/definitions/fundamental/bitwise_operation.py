from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.fundamental.binary_representation import BINARY_REPRESENTATION
from definit_db.data.field.computer_science.definitions.fundamental.bit import BIT
from definit_db.data.field.computer_science.definitions.fundamental.data import DATA
from definit_db.data.field.computer_science.definitions.fundamental.operation import OPERATION
from definit_db.data.field.mathematics.definitions.algorithm.fundamental.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.definitions.fundamental.and_operator import AND_OPERATOR
from definit_db.data.field.mathematics.definitions.fundamental.input_data import INPUT_DATA
from definit_db.data.field.mathematics.definitions.fundamental.output import OUTPUT


class _BitwiseOperation(Definition):
    forms = ("bitwise", "bitwise operations")

    def _get_content(self) -> str:
        return f"""
An {OPERATION.key.get_reference()} that acts on individual {BIT.key.get_reference("bits")} within a
{BINARY_REPRESENTATION.key.get_reference(phrase="binary representation")}. Bitwise operations work directly on the
{BIT.key.get_reference(phrase="bits")} of {DATA.key.get_reference()}, allowing for
{EFFICIENCY.key.get_reference(phrase="efficient")} manipulation and comparison
at the lowest level of representation.

---

Applying the bitwise {AND_OPERATOR.key.get_reference(phrase="AND")} {OPERATION.key.get_reference(phrase="operation")}
to 1010 and 1100 produces 1000: each {OUTPUT.key.get_reference(phrase="output")}
{BIT.key.get_reference(phrase="bit")} is 1 only where both corresponding
{INPUT_DATA.key.get_reference(phrase="input")} {BIT.key.get_reference(phrase="bits")} are 1.
"""


BITWISE_OPERATION = _BitwiseOperation(
    DefinitionKey(name="bitwise operation", field=FieldName.COMPUTER_SCIENCE),
    aliases=("bitwise operator",),
)
