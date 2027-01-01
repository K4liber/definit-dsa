from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computer import COMPUTER
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.disk import DISK
from definit_db.data.field.computer_science.file_storage import FILE_STORAGE
from definit_db.data.field.computer_science.hardware import HARDWARE
from definit_db.data.field.computer_science.operation import OPERATION
from definit_db.data.field.computer_science.pixel import PIXEL
from definit_db.data.field.computer_science.storage import STORAGE
from definit_db.data.field.mathematics.efficiency import EFFICIENCY
from definit_db.data.field.mathematics.information import INFORMATION
from definit_db.data.field.mathematics.instruction import INSTRUCTION


class _ComputerMemory(Definition):
    plain_mentions = ("power", "processed",)

    def _get_content(self) -> str:
        return f"""
A {HARDWARE.key.get_reference()} component that {STORAGE.key.get_reference(phrase="stores")} {DATA.key.get_reference()} for immediate use by a
{COMPUTER.key.get_reference()}. It provides temporary {STORAGE.key.get_reference(phrase="storage")} for
{INSTRUCTION.key.get_reference("instructions")} and {DATA.key.get_reference(phrase="data")} that are actively being
processed or accessed, enabling the {COMPUTER.key.get_reference("computer")} to
perform {OPERATION.key.get_reference("operations")} {EFFICIENCY.key.get_reference("efficiently")}.

---

When you open a photo, the {INFORMATION.key.get_reference()} describing its
{PIXEL.key.get_reference("pixels")} is loaded from
{FILE_STORAGE.key.get_reference(phrase="file storage")} into memory so
that each edit appears instantly while you work. If power is lost before saving, the in-memory contents disappear —
they are held only temporarily while you work, unlike files {STORAGE.key.get_reference(phrase="stored")} on {DISK.key.get_reference(phrase="disk")} which
persist.

:::question
In this example, where is the {INFORMATION.key.get_reference(phrase="information")} loaded for immediate use?
- A) The {DISK.key.get_reference(phrase="disk")}
- B) A file
- C) Computer memory
- D) The user's screen
Correct: C
:::
"""


COMPUTER_MEMORY = _ComputerMemory(DefinitionKey(name="computer memory", field=FieldName.COMPUTER_SCIENCE))
