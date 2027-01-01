from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.computer_memory import COMPUTER_MEMORY
from definit_db.data.field.computer_science.disk import DISK
from definit_db.data.field.computer_science.memory_allocation import MEMORY_ALLOCATION
from definit_db.data.field.computer_science.memory_buffer import MEMORY_BUFFER
from definit_db.data.field.computer_science.operation import OPERATION
from definit_db.data.field.computer_science.program import PROGRAM


class _Deallocation(Definition):
    forms = (
        "deallocated",
        "deallocating",
        "freed",
        "deallocate",
        "deallocates",
        "free",
    )

    def _get_content(self) -> str:
        return f"""
The {OPERATION.key.get_reference()} of releasing a block of 
{COMPUTER_MEMORY.key.get_reference(phrase="computer memory")} that was previously reserved through 
{MEMORY_ALLOCATION.key.get_reference(phrase="memory allocation")}, returning it to the pool of memory available for future use by a 
{PROGRAM.key.get_reference()}.

---

For example, after a {PROGRAM.key.get_reference(phrase="program")} {MEMORY_ALLOCATION.key.get_reference(phrase="allocates")} a block to hold a temporary
{MEMORY_BUFFER.key.get_reference(phrase="buffer")} and finishes using it, it deallocates the block so the same
memory can be reused for
a later allocation. Forgetting to deallocate blocks that are no longer needed gradually exhausts the available memory.

:::question
A temporary block is no longer needed. Which option describes what deallocation should do?
- A) Reserving new memory
- B) Deleting a {PROGRAM.key.get_reference(phrase="program")}
- C) Writing to {DISK.key.get_reference(phrase="disk")}
- D) Releasing a block of {COMPUTER_MEMORY.key.get_reference(phrase="computer memory")} previously reserved through {MEMORY_ALLOCATION.key.get_reference(phrase="memory allocation")}, returning it for future use
Correct: D
:::
"""


DEALLOCATION = _Deallocation(
    DefinitionKey(name="deallocation", field=FieldName.COMPUTER_SCIENCE),
    aliases=("memory deallocation", "freeing"),
)
