from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.mathematics.definitions.fundamental.number import NUMBER
from definit_db.data.field.mathematics.definitions.fundamental.object import OBJECT


class _Symbol(Definition):
    forms = ("symbols",)

    def _get_content(self) -> str:
        return f"""
An {OBJECT.key.get_reference()} (such as a mark, sign, or letter) that by convention stands for something other
than itself, such as a {NUMBER.key.get_reference()}, an idea, or a thing. What a symbol stands for comes from
convention, not from its shape, and the same thing can be represented by different symbols.

---

The mark "7" is a symbol: it is only a shape, but by convention it stands for the {NUMBER.key.get_reference()} seven.
The same {NUMBER.key.get_reference()} is written as "VII" in Roman numerals and as the word "seven": three different
symbols for one {NUMBER.key.get_reference()}.
"""


SYMBOL = _Symbol(
    key=DefinitionKey(
        name="symbol",
        field=FieldName.MATHEMATICS,
    ),
)
