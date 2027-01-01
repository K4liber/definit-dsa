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
that has one of two possible values usually denoted true and false. Boolean is a 
{BIT_FIELD.key.get_reference(phrase="bit field")} that {STORAGE.key.get_reference(phrase="stores")} a single {BIT.key.get_reference(phrase="bit")} of 
{INFORMATION.key.get_reference(phrase="information")}.

---

A boolean can represent whether a light is on (true) or off (false). Since there are only two possibilities, a 
single {BIT.key.get_reference(phrase="bit")} suffices to distinguish them.

:::question
Why does a single {BIT.key.get_reference(phrase="bit")} suffice to {STORAGE.key.get_reference(phrase="store")} a boolean?
- A) Because a boolean is large
- B) Because {BIT.key.get_reference(phrase="bits")} {STORAGE.key.get_reference(phrase="store")} text
- C) Because a boolean has only two possible values, true and false
- D) Because a boolean has three values
Correct: C
:::
"""


BOOLEAN = _Boolean(
    key=DefinitionKey(
        name="boolean",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("bool",),
)
