from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.bit import BIT
from definit_db.data.field.mathematics.integer import INTEGER


class _SignedInteger(Definition):
    forms = ("signed integers", "signed")

    def _get_content(self) -> str:
        return f"""
A signed integer uses a representation that allows negative {INTEGER.key.get_reference(phrase="integers")} as
well as zero and positive {INTEGER.key.get_reference(phrase="integers")}.

---

A common signed representation using eight {BIT.key.get_reference(phrase="bits")} covers -128 through 127. It can
represent -1 but not 200.

:::question
A common signed representation using eight {BIT.key.get_reference(phrase="bits")} covers -128 through 127. Which new value can it not represent?
- A) -1
- B) 0
- C) 127
- D) 128
Correct: D
:::
"""


SIGNED_INTEGER = _SignedInteger(
    key=DefinitionKey(name="signed integer", field=FieldName.COMPUTER_SCIENCE),
)
