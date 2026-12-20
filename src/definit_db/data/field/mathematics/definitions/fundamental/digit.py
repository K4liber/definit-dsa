from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.fundamental.binary_representation import BINARY_REPRESENTATION
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.sequence import SEQUENCE
from definit_db.data.field.mathematics.definitions.fundamental.symbol import SYMBOL


class _Digit(Definition):
    forms = ("digits",)

    def _get_content(self) -> str:
        return f"""
A single {SYMBOL.key.get_reference()} used to write {NUMBER.key.get_reference(phrase="numbers")}. In the decimal
system the digits are 0, 1, 2, 3, 4, 5, 6, 7, 8, and 9; in the {BINARY_REPRESENTATION.key.get_reference(phrase="binary")} system the only digits are 0 and 1.
A {NUMBER.key.get_reference()} is written as a {SEQUENCE.key.get_reference()} of digits, and every digit has its own
position in that {SEQUENCE.key.get_reference()}.

---

The {NUMBER.key.get_reference()} 305 is written with three digits: "3", "0", and "5". The digit "0" contributes
nothing here, but it still occupies a position, so 305 differs from 35 and from 350.
"""


DIGIT = _Digit(
    key=DefinitionKey(
        name="digit",
        field=FieldName.MATHEMATICS,
    ),
)
