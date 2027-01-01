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
In this example, which value can the representation not represent?
- A) 200
- B) 0
- C) -1
- D) 255
Correct: C
:::
"""


UNSIGNED_INTEGER = _UnsignedInteger(
    key=DefinitionKey(name="unsigned integer", field=FieldName.COMPUTER_SCIENCE),
)
