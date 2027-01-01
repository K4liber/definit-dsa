from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.bit import BIT
from definit_db.data.field.computer_science.bit_field import BIT_FIELD
from definit_db.data.field.computer_science.primitive_data_type import PRIMITIVE_DATA_TYPE
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.information import INFORMATION


class _Boolean(Definition):
    def _get_content(self) -> str:
        return f"""
Boolean is a {PRIMITIVE_DATA_TYPE.key.get_reference(phrase="primitive data type")}
that has one of two possible values usually denoted true and false. Boolean can be represented by a single
{BIT.key.get_reference(phrase="bit")} of {INFORMATION.key.get_reference(phrase="information")}, but a
{BIT_FIELD.key.get_reference(phrase="bit field")} can {STORAGE.key.get_reference(phrase="store")} it with more than one
{BIT.key.get_reference(phrase="bit")}.

---

A boolean can represent whether a light is on (true) or off (false). Since there are only two possibilities, a 
single {BIT.key.get_reference(phrase="bit")} suffices to distinguish them.

:::question
Four independent boolean values must be kept. What minimum number of {BIT.key.get_reference(phrase="bits")} is needed?
- A) 2
- B) 4
- C) 8
- D) 16
Correct: B
:::
"""


BOOLEAN = _Boolean(
    key=DefinitionKey(
        name="boolean",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("bool",),
)
