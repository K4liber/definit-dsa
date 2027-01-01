from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.binary_representation import BINARY_REPRESENTATION
from definit_db.data.field.computer_science.bit import BIT
from definit_db.data.field.computer_science.bitwise_operation import BITWISE_OPERATION
from definit_db.data.field.mathematics.and_operator import AND_OPERATOR


class _Bitmask(Definition):
    plain_mentions = (
        "set",
        "test",
    )

    def _get_content(self) -> str:
        return f"""
A {BINARY_REPRESENTATION.key.get_reference(phrase="binary representation")} pattern 
whose {BIT.key.get_reference(phrase="bits")} are used with 
{BITWISE_OPERATION.key.get_reference(phrase="bitwise operations")} to select, set, clear, toggle, or test corresponding 
{BIT.key.get_reference(phrase="bits")} in another value.

---

The bitmask 0010 can be combined with a {BITWISE_OPERATION.key.get_reference(phrase="bitwise")} {AND_OPERATOR.key.get_reference(phrase="AND operation")} on 0110 to test
whether {BIT.key.get_reference(phrase="bit")} 1 is set: 0010 {AND_OPERATOR.key.get_reference(phrase="AND")} 0110 = 0010,
which is nonzero, so {BIT.key.get_reference(phrase="bit")} 1 of 0110 is set.

:::question
What does the bitmask `0100` {AND_OPERATOR.key.get_reference(phrase="AND")} `1010` equal, and what does it tell you about {BIT.key.get_reference(phrase="bit")} 2?
- A) `0000`, so {BIT.key.get_reference(phrase="bit")} 2 is not set
- B) `0100`, so {BIT.key.get_reference(phrase="bit")} 2 is set
- C) `1010`, so {BIT.key.get_reference(phrase="bit")} 2 is set
- D) `0000`, so {BIT.key.get_reference(phrase="bit")} 2 is set
Correct: A
:::
"""


BITMASK = _Bitmask(
    key=DefinitionKey(
        name="bitmask",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("bit mask",),
)
