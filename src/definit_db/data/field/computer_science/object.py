from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computer import COMPUTER
from definit_db.data.field.computer_science.data_structure import DATA_STRUCTURE


class _Object(Definition):
    forms = ("instances", "objects")

    def _get_content(self) -> str:
        return f"""
A concrete realization of a {DATA_STRUCTURE.key.get_reference(phrase="data structure")}.

---

A {DATA_STRUCTURE.key.get_reference(phrase="data structure")} holding the particular
numbers 72, 85, and 90 is an object.

:::question
What is an object in {COMPUTER.key.get_reference(phrase="computer")} science?
- A) A mathematical abstraction only
- B) The {DATA_STRUCTURE.key.get_reference(phrase="data structure")} itself
- C) A concrete realization of a {DATA_STRUCTURE.key.get_reference(phrase="data structure")}, such as one holding the particular numbers 72, 85, and 90
- D) A physical component of a {COMPUTER.key.get_reference(phrase="computer")}
Correct: C
:::
"""


OBJECT = _Object(
    key=DefinitionKey(
        name="object",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["instance"],
)
