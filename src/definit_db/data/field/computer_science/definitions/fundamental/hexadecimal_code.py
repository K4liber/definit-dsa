from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.digit import DIGIT
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.numeral_system import NUMERAL_SYSTEM
from definit_db.data.field.mathematics.definitions.fundamental.radix import RADIX


class _HexadecimalCode(Definition):
    def _get_content(self) -> str:
        return f"""
A representation of a {NUMBER.key.get_reference(phrase="value")} written in the 
hexadecimal {NUMERAL_SYSTEM.key.get_reference("numeral system")}.

Hexadecimal is a positional {NUMERAL_SYSTEM.key.get_reference(phrase="numeral system")} with
{RADIX.key.get_reference("radix")} 16, commonly using {DIGIT.key.get_reference(phrase="digits")} 0-9 and letters A-F.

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
