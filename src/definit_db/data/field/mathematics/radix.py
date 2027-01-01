from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.binary_representation import BINARY_REPRESENTATION
from definit_db.data.field.computer_science.hexadecimal_code import HEXADECIMAL_CODE
from definit_db.data.field.mathematics.digit import DIGIT
from definit_db.data.field.mathematics.distinctness import DISTINCTNESS


class _Radix(Definition):
    forms = ("based",)

    plain_mentions = ("means",)

    def _get_content(self) -> str:
        return f"""
A radix is the base of a positional notation. It is the count of
{DISTINCTNESS.key.get_reference(phrase="distinct")} {DIGIT.key.get_reference(phrase="digits")}, including zero, used
to represent
numbers in that
notation.

---

Radix 10 (decimal): {DIGIT.key.get_reference(phrase="digits")} 0–9. The number 42
means 4×10 + 2.

Radix 2  ({BINARY_REPRESENTATION.key.get_reference(phrase="binary")}):  {DIGIT.key.get_reference(phrase="digits")} 0–1. The number 101 means
1×4 + 0×2 + 1 = 5.

Radix 16 ({HEXADECIMAL_CODE.key.get_reference(phrase="hexadecimal")}): {DIGIT.key.get_reference(phrase="digits")} 0–9 and
A–F. The
number 1F means 1×16 + 15 = 31.

:::question
What is the radix of a positional notation?
- A) The largest number representable
- B) The number of positions
- C) The count of {DISTINCTNESS.key.get_reference(phrase="distinct")} {DIGIT.key.get_reference(phrase="digits")}, including zero, used to represent numbers in that notation
- D) The value of the leftmost {DIGIT.key.get_reference(phrase="digit")}
Correct: C
:::
"""


RADIX = _Radix(
    key=DefinitionKey(
        name="radix",
        field=FieldName.MATHEMATICS,
    ),
    aliases=["base"],
)
