from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.disk import DISK
from definit_db.data.field.computer_science.memory_address import MEMORY_ADDRESS
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.computer_science.variable import VARIABLE
from definit_db.data.field.mathematics.information import INFORMATION


class _Pointer(Definition):
    forms = (
        "pointers",
        "references",
        "refers",
        "referred",
        "refer",
    )

    plain_mentions = ("temperature",)

    def _get_content(self) -> str:
        return f"""
A {VARIABLE.key.get_reference()} whose value is a {MEMORY_ADDRESS.key.get_reference(phrase="memory address")}: it
refers to a
location in {COMPUTER_MEMORY.key.get_reference(phrase="computer memory")}. A pointer can be used to indirectly access
{INFORMATION.key.get_reference()} {STORAGE.key.get_reference(phrase="stored")} at that location.

---

Suppose memory holds a temperature reading at {MEMORY_ADDRESS.key.get_reference(phrase="address")} 100. A pointer
whose value is 100 lets a
{PROGRAM.key.get_reference(phrase="program")} read or
update that reading without copying it. Many pointers can refer to the same location, so an update made through
one pointer is immediately visible through any other pointer to that location.

:::question
In this example, what does a pointer whose value is 100 let a {PROGRAM.key.get_reference(phrase="program")} do?
- A) Delete the reading
- B) Move the reading to {DISK.key.get_reference(phrase="disk")}
- C) Read or update that reading without copying it
- D) Nothing
Correct: C
:::
"""


POINTER = _Pointer(
    key=DefinitionKey(
        name="pointer",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["reference"],
)
