from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.digit import DIGIT
from definit_db.data.field.mathematics.symbol import SYMBOL


class _HexadecimalCode(Definition):
    def _get_content(self) -> str:
        return f"""
A representation of a value written in hexadecimal.

Hexadecimal is a positional system with sixteen {SYMBOL.key.get_reference(phrase="symbols")}: the 
{DIGIT.key.get_reference(phrase="digits")} 0-9 and the letters A-F. Each position is worth sixteen times the 
position to its right.

---

The decimal number 255 is represented in hexadecimal as FF: reading right to left,
F is 15 in the ones place and F is 15 in the sixteens place, so 15x16 + 15 = 240 + 15 = 255.

:::question
Why does FF in hexadecimal equal 255?
- A) Because F is 16
- B) Because F is 15: 15×16 + 15 = 255
- C) Because FF represents 15 + 15
- D) Because hexadecimal has ten {SYMBOL.key.get_reference(phrase="symbols")}
Correct: B
:::
"""


HEXADECIMAL_CODE = _HexadecimalCode(
    key=DefinitionKey(
        name="hexadecimal code",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("hex", "hexadecimal", "base-16"),
)
