from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.bit import BIT
from definit_db.data.field.mathematics.integer import INTEGER


class _UnsignedInteger(Definition):
    forms = ("unsigned integers", "unsigned")

    def _get_content(self) -> str:
        return f"""
An unsigned integer uses a representation that allows only zero and positive
{INTEGER.key.get_reference(phrase="integers")}.

---

With eight {BIT.key.get_reference(phrase="bits")}, an unsigned integer can represent 0 through 255. It can
represent 200 but not -1.

:::question
With eight {BIT.key.get_reference(phrase="bits")}, an unsigned integer can represent 0 through 255. Which new value can it not represent?
- A) 0
- B) 200
- C) 255
- D) 256
Correct: D
:::
"""


UNSIGNED_INTEGER = _UnsignedInteger(
    key=DefinitionKey(name="unsigned integer", field=FieldName.COMPUTER_SCIENCE),
)
