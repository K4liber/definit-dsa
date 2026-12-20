from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.digit import DIGIT
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.symbol import SYMBOL


class _HexadecimalCode(Definition):
    def _get_content(self) -> str:
        return f"""
A representation of a {NUMBER.key.get_reference(phrase="value")} written in hexadecimal.

Hexadecimal is a positional system with sixteen {SYMBOL.key.get_reference(phrase="symbols")}: the 
{DIGIT.key.get_reference(phrase="digits")} 0-9 and the letters A-F. Each position is worth sixteen times the 
position to its right.

---

The decimal {NUMBER.key.get_reference(phrase="number")} 255 is represented in hexadecimal as FF: reading right to left,
F is 15 in the ones place and F is 15 in the sixteens place, so 15x16 + 15 = 240 + 15 = 255.
"""


HEXADECIMAL_CODE = _HexadecimalCode(
    key=DefinitionKey(
        name="hexadecimal code",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("hex", "hexadecimal", "base-16"),
)
