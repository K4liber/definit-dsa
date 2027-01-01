from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.object import OBJECT


class _Symbol(Definition):
    forms = ("symbols",)

    def _get_content(self) -> str:
        return f"""
An {OBJECT.key.get_reference()} (such as a mark, sign, or letter) that by convention stands for something other
than itself, such as a number, an idea, or a thing. What a symbol stands for comes from
convention, not from its shape, and the same thing can be represented by different symbols.

---

The mark "7" is a symbol: it is only a shape, but by convention it stands for the number seven.
The same number is written as "VII" in Roman numerals and as the word "seven": three different
symbols for one number.

:::question
The mark `7` and the Roman numeral `VII` stand for the same number, although their shapes differ. Which option explains what determines what they stand for?
- A) From its shape
- B) From the number of letters it has
- C) From its size
- D) From convention, not from its shape
Correct: D
:::
"""


SYMBOL = _Symbol(
    key=DefinitionKey(
        name="symbol",
        field=FieldName.MATHEMATICS,
    ),
)
