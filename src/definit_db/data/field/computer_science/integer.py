from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.bit import BIT
from definit_db.data.field.computer_science.primitive_data_type import PRIMITIVE_DATA_TYPE
from definit_db.data.field.computer_science.signed_integer import SIGNED_INTEGER
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.integer import INTEGER as MATH_INTEGER
from definit_db.data.field.mathematics.interval import INTERVAL


class _Integer(Definition):
    forms = ("integers",)

    def _get_content(self) -> str:
        return f"""
A {PRIMITIVE_DATA_TYPE.key.get_reference(phrase="primitive data type")} that represents {MATH_INTEGER.key.get_reference(phrase="whole numbers")}, i.e. {MATH_INTEGER.key.get_reference(phrase="integers")} {STORAGE.key.get_reference(phrase="stored")} using a
fixed number of {BIT.key.get_reference(phrase="bits")}. Integers can be positive,
negative, or zero.

---

A {SIGNED_INTEGER.key.get_reference(phrase="signed")} 8-{BIT.key.get_reference(phrase="bit")} integer can
{STORAGE.key.get_reference(phrase="store")} values from -128 to 127. The value 42 fits, while
200 does not, because it exceeds the {INTERVAL.key.get_reference(phrase="range")} that 8
{BIT.key.get_reference(phrase="bits")} can hold.

:::question
A {SIGNED_INTEGER.key.get_reference(phrase="signed")} 8-{BIT.key.get_reference(phrase="bit")} integer uses the same {INTERVAL.key.get_reference(phrase="range")}. Which value does not fit?
- A) 100
- B) -120
- C) 129
- D) 0
Correct: C
:::
"""


INTEGER = _Integer(
    key=DefinitionKey(
        name="integer",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["int"],
)
