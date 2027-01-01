from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.list import LIST
from definit_db.data.field.computer_science.null import NULL
from definit_db.data.field.computer_science.string import STRING
from definit_db.data.field.mathematics.order import ORDER


class _JSON(Definition):
    def _get_content(self) -> str:
        return f"""
JSON is a text format for sending {DATA.key.get_reference(phrase="data")}. It represents values using numbers,
{STRING.key.get_reference(phrase="strings")}, true, false, {NULL.key.get_reference(phrase="null")}, {ORDER.key.get_reference(phrase="ordered")}
{LIST.key.get_reference(phrase="lists")} and groups of name and value pairs.

---

`{{"name": "Ada", "age": 30}}` gives two named values. The name is a {STRING.key.get_reference(phrase="string")}
and the age is a number.

:::question
`{{"name": "Ada", "age": 30, "active": true}}` is a JSON value. Which values does it contain?
- A) A {STRING.key.get_reference(phrase="string")} and a number
- B) Two numbers
- C) A {STRING.key.get_reference(phrase="string")}, a number, and true
- D) A {LIST.key.get_reference(phrase="list")} and {NULL.key.get_reference(phrase="null")}
Correct: C
:::
"""


JSON = _JSON(
    key=DefinitionKey(name="JSON", field=FieldName.COMPUTER_SCIENCE),
    aliases=("JavaScript Object Notation",),
)
