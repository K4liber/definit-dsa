from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.binary_representation import BINARY_REPRESENTATION
from definit_db.data.field.computer_science.bit import BIT
from definit_db.data.field.computer_science.bitwise_operation import BITWISE_OPERATION
from definit_db.data.field.computer_science.operation import OPERATION
from definit_db.data.field.mathematics.algorithm import ALGORITHM
from definit_db.data.field.mathematics.and_operator import AND_OPERATOR
from definit_db.data.field.mathematics.computation import COMPUTATION
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.or_operator import OR_OPERATOR


class _BitManipulation(Definition):
    plain_mentions = (
        "direct",
        "set",
        "setting",
    )

    def _get_content(self) -> str:
        return f"""
A technique that uses {BITWISE_OPERATION.key.get_reference(phrase="bitwise operations")} 
to perform direct {OPERATION.key.get_reference(phrase="operations")} on individual 
{BIT.key.get_reference(phrase="bits")} or groups of {BIT.key.get_reference(phrase="bits")} in a 
{BINARY_REPRESENTATION.key.get_reference(phrase="binary representation")}. It is commonly used in 
{ALGORITHM.key.get_reference(phrase="algorithms")} for tasks like setting, clearing, toggling, or checking specific 
{BIT.key.get_reference(phrase="bits")}, as well as performing {EFFICIENCY.key.get_reference(phrase="efficient")} 
{COMPUTATION.key.get_reference(phrase="computations")}.

---

To check whether the third {BIT.key.get_reference(phrase="bit")} of `1010` is set, a mask `0100` is applied with a
{BITWISE_OPERATION.key.get_reference(phrase="bitwise")} {AND_OPERATOR.key.get_reference(phrase="AND")}: `1010 AND 0100` yields `0000`, so the
{BIT.key.get_reference("bit")} is 0. To set that same
{BIT.key.get_reference("bit")}, a mask `0100` is applied with a {BITWISE_OPERATION.key.get_reference(phrase="bitwise")} {OR_OPERATOR.key.get_reference(phrase="OR")}:
`1010 OR 0100` yields `1110`, turning the
{BIT.key.get_reference(phrase="bit")} on without changing the others.

:::question
In this example, which {BITWISE_OPERATION.key.get_reference(phrase="bitwise operation")} checks whether the third {BIT.key.get_reference(phrase="bit")} is set using mask `0100`?
- A) {AND_OPERATOR.key.get_reference(phrase="AND")}
- B) {OR_OPERATOR.key.get_reference(phrase="OR")}
- C) `XOR`
- D) `NOT`
Correct: A
:::
"""


BIT_MANIPULATION = _BitManipulation(
    DefinitionKey(name="bit manipulation", field=FieldName.COMPUTER_SCIENCE),
    aliases=("bit twiddling",),
)
