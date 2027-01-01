from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computer import COMPUTER
from definit_db.data.field.computer_science.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.data import DATA
from definit_db.data.field.computer_science.disk import DISK
from definit_db.data.field.computer_science.file_storage import FILE_STORAGE
from definit_db.data.field.computer_science.hardware import HARDWARE
from definit_db.data.field.computer_science.input_output import INPUT_OUTPUT
from definit_db.data.field.computer_science.memory_allocation import MEMORY_ALLOCATION
from definit_db.data.field.computer_science.processor import PROCESSOR
from definit_db.data.field.computer_science.program import PROGRAM
from definit_db.data.field.computer_science.software_system import SOFTWARE_SYSTEM
from definit_db.data.field.mathematics.resources import RESOURCES


class _OperatingSystem(Definition):
    def _get_content(self) -> str:
        return f"""
An operating {SOFTWARE_SYSTEM.key.get_reference(phrase="system")} that manages a
{COMPUTER.key.get_reference(phrase="computer")}'s {HARDWARE.key.get_reference(phrase="hardware")} and
{PROGRAM.key.get_reference(phrase="software")} {RESOURCES.key.get_reference(phrase="resources")}. It {MEMORY_ALLOCATION.key.get_reference(phrase="allocates")}
{COMPUTER_MEMORY.key.get_reference(phrase="memory")} to running {PROGRAM.key.get_reference(phrase="programs")},
schedules their use of the {HARDWARE.key.get_reference(phrase="hardware")}, and provides services they rely on, such as
{FILE_STORAGE.key.get_reference(phrase="file storage")} and {INPUT_OUTPUT.key.get_reference(phrase="input/output")}.

---

When several {PROGRAM.key.get_reference(phrase="programs")} run at once on a laptop, the operating system decides which
one may use the {PROCESSOR.key.get_reference(phrase="processor")} next, how much
{COMPUTER_MEMORY.key.get_reference(phrase="memory")} each receives, and how
they take turns reading from the {DISK.key.get_reference(phrase="disk")}. A
{PROGRAM.key.get_reference(phrase="program")} never touches the {HARDWARE.key.get_reference(phrase="hardware")}
directly; instead it asks the operating system, which mediates access so the
{PROGRAM.key.get_reference(phrase="programs")} do not interfere with each other.

:::question
If the operating system did not check {HARDWARE.key.get_reference(phrase="hardware")} access between {PROGRAM.key.get_reference(phrase="programs")}, what could happen?
- A) The {PROGRAM.key.get_reference(phrase="programs")} could interfere with each other
- B) The {PROGRAM.key.get_reference(phrase="programs")} would become larger
- C) {DATA.key.get_reference(phrase="Data")} would cost nothing
- D) Every {PROGRAM.key.get_reference(phrase="program")} would use a new language
Correct: A
:::
"""


OPERATING_SYSTEM = _OperatingSystem(
    key=DefinitionKey(
        name="operating system",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=["OS"],
)
