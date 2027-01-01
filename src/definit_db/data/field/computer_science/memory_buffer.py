from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.disk import DISK


class _MemoryBuffer(Definition):
    forms = ("buffer", "buffers")

    def _get_content(self) -> str:
        return f"""
A buffer is an area of {COMPUTER_MEMORY.key.get_reference(phrase="computer memory")} that temporarily holds
{DATA.key.get_reference(phrase="data")} as it moves from one place to another.

---

A video player can keep several seconds of video in a buffer. It can keep playing through a short delay in
receiving more {DATA.key.get_reference(phrase="data")}.

:::question
In this example, what is the area of {COMPUTER_MEMORY.key.get_reference(phrase="computer memory")}?
- A) A {DISK.key.get_reference(phrase="disk")}
- B) A file
- C) A user screen
- D) A buffer
Correct: D
:::
"""


MEMORY_BUFFER = _MemoryBuffer(
    key=DefinitionKey(name="memory buffer", field=FieldName.COMPUTER_SCIENCE),
)
